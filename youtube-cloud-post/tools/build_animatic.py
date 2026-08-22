#!/usr/bin/env python3
"""
build_animatic.py
=================

Builds a watchable, uploadable animatic for a single episode out of the still
artwork in `youtube-cloud-post/assets/shots/` plus recorded voiceover in
`youtube-cloud-post/audio/`.

Two renders come out of one shot list:

  * a 16:9 1920x1080 master for the main channel
  * a 9:16 1080x1920 vertical cut for YouTube Shorts (blurred edge fill, so no
    composition is lost to cropping)

Each shot gets a slow Ken Burns move, shots cross-fade, voiceover lines are
placed at absolute timecodes, and audio is mastered to -14 LUFS.

    python youtube-cloud-post/tools/build_animatic.py --episode 1
    python youtube-cloud-post/tools/build_animatic.py --episode 1 --only wide
    python youtube-cloud-post/tools/build_animatic.py --episode 1 --ffmpeg .cache/bin/ffmpeg
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FPS = 30
XFADE = 0.5


@dataclass
class Shot:
    image: str
    seconds: float
    move: str = "in"          # in | out | left | right | none
    note: str = ""


@dataclass
class Line:
    audio: str
    at: float                 # absolute start time, seconds
    note: str = ""


@dataclass
class Episode:
    number: int
    slug: str
    shots: list[Shot]
    lines: list[Line] = field(default_factory=list)
    caption: str = ""         # burned-in label, vertical cut only


EPISODES: dict[int, Episode] = {
    1: Episode(
        number=1,
        slug="EP01_the_parcel_that_wouldnt_stay_shut",
        caption="EP01  \u00b7  Tara & the Cloud Post",
        shots=[
            Shot("assets/shots/EP01_01_cold_open_chase.jpg", 5.0, "in",
                 "COLD OPEN - the parcel escapes along the cable"),
            Shot("assets/shots/EP01_02_sock_on_face.jpg", 4.5, "out",
                 "COLD OPEN - one sock, one slow blink"),
            Shot("assets/shots/EP01_03_tying_string.jpg", 4.5, "in",
                 "THE PARCEL - Tashi ties the red string"),
            Shot("assets/shots/EP01_04_bag_lump.jpg", 4.0, "right",
                 "THE JOURNEY - the mailbag waves"),
            Shot("assets/shots/EP01_04b_sitting_on_parcel.jpg", 4.5, "in",
                 "THE SNOWBALL - do not sit on the parcel"),
            Shot("assets/shots/EP01_05_sock_sky.jpg", 6.5, "out",
                 "WOW SHOT - one hundred socks over the cloud sea"),
            Shot("assets/shots/EP01_07_last_sock.jpg", 4.5, "in",
                 "THE TURN - one sock left, and a sorry"),
            Shot("assets/shots/EP01_06_granny_socks.jpg", 5.5, "left",
                 "THE TURN - a whole garden of socks"),
            Shot("assets/brand/logo.png", 7.2, "none", "OUTRO CARD"),
        ],
        lines=[
            Line("audio/ep01_vo_01.mp3", 0.8, "One parcel. One red string."),
            Line("audio/ep01_vo_02.mp3", 10.8, "Do not pull the string."),
            Line("audio/ep01_vo_03.mp3", 27.6, "One hundred socks later..."),
            Line("audio/ep01_vo_04.mp3", 34.9, "Subscribe card"),
        ],
    )
}


def ken_burns(shot: Shot, frames: int, w: int, h: int) -> str:
    if shot.move == "in":
        return f"zoompan=z='min(1.0+0.00040*on,1.13)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={w}x{h}:fps={FPS}"
    if shot.move == "out":
        return f"zoompan=z='max(1.13-0.00040*on,1.0)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={w}x{h}:fps={FPS}"
    if shot.move == "left":
        return f"zoompan=z='1.10':x='(iw-iw/zoom)*(on/{frames})':y='ih/2-(ih/zoom/2)':d={frames}:s={w}x{h}:fps={FPS}"
    if shot.move == "right":
        return f"zoompan=z='1.10':x='(iw-iw/zoom)*(1-on/{frames})':y='ih/2-(ih/zoom/2)':d={frames}:s={w}x{h}:fps={FPS}"
    return f"zoompan=z='min(1.0+0.00012*on,1.04)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={w}x{h}:fps={FPS}"


def shot_chain(i: int, shot: Shot, w: int, h: int, vertical: bool) -> str:
    frames = max(int(round(shot.seconds * FPS)), 1)
    kb = ken_burns(shot, frames, w, h)
    if not vertical:
        return (
            f"[{i}:v]scale={w*2}:{h*2}:force_original_aspect_ratio=increase,"
            f"crop={w*2}:{h*2},setsar=1,{kb},format=yuv420p[v{i}]"
        )
    # Vertical: blurred cover behind, full uncropped image centred on top.
    return (
        f"[{i}:v]split=2[b{i}][f{i}];"
        f"[b{i}]scale={w*2}:{h*2}:force_original_aspect_ratio=increase,crop={w*2}:{h*2},"
        f"boxblur=40:1,eq=brightness=-0.08[bg{i}];"
        f"[f{i}]scale={w*2}:-1[fg{i}];"
        f"[bg{i}][fg{i}]overlay=(W-w)/2:(H-h)/2,setsar=1,{kb},format=yuv420p[v{i}]"
    )


def has_drawtext(ffmpeg: str) -> bool:
    """Some static ffmpeg builds ship without libfreetype, so drawtext is absent."""
    try:
        res = subprocess.run([ffmpeg, "-hide_banner", "-filters"],
                             capture_output=True, text=True, timeout=30)
    except Exception:
        return False
    return any(line.split()[1:2] == ["drawtext"] for line in res.stdout.splitlines() if line.strip())


def build(ep: Episode, vertical: bool, ffmpeg: str, out: Path) -> None:
    w, h = (1080, 1920) if vertical else (1920, 1080)

    parts = [shot_chain(i, s, w, h, vertical) for i, s in enumerate(ep.shots)]

    prev, elapsed = "v0", ep.shots[0].seconds
    for i in range(1, len(ep.shots)):
        offset = elapsed - XFADE
        label = f"x{i}"
        parts.append(
            f"[{prev}][v{i}]xfade=transition=fade:duration={XFADE}:offset={offset:.3f}[{label}]"
        )
        prev = label
        elapsed = offset + ep.shots[i].seconds  # xfade overlaps, timeline shortens

    tail = f"[{prev}]fade=t=in:st=0:d=0.6,fade=t=out:st={elapsed - 1.0:.3f}:d=1.0"
    if vertical and ep.caption and Path(FONT).exists() and has_drawtext(ffmpeg):
        safe = ep.caption.replace(":", r"\:").replace("'", r"\'")
        tail += (
            f",drawtext=fontfile={FONT}:text='{safe}':fontsize=38:fontcolor=white:"
            f"borderw=4:bordercolor=black@0.85:x=(w-text_w)/2:y=h-190"
        )
    parts.append(tail + "[vout]")

    # Voiceover: delay each line to its cue, then mix.
    n = len(ep.shots)
    for j, line in enumerate(ep.lines):
        ms = int(line.at * 1000)
        parts.append(f"[{n + j}:a]adelay={ms}|{ms},apad[a{j}]")
    if len(ep.lines) > 1:
        parts.append(
            "".join(f"[a{j}]" for j in range(len(ep.lines)))
            + f"amix=inputs={len(ep.lines)}:normalize=0:dropout_transition=0,"
            f"atrim=0:{elapsed:.3f},loudnorm=I=-14:TP=-1:LRA=11[aout]"
        )
    else:
        parts.append(f"[a0]atrim=0:{elapsed:.3f},loudnorm=I=-14:TP=-1:LRA=11[aout]")

    cmd = [ffmpeg, "-y", "-nostdin"]
    for shot in ep.shots:
        cmd += ["-loop", "1", "-t", str(shot.seconds), "-i", str(ROOT / shot.image)]
    for line in ep.lines:
        cmd += ["-i", str(ROOT / line.audio)]

    cmd += [
        "-filter_complex", ";".join(parts),
        "-map", "[vout]", "-map", "[aout]",
        "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-pix_fmt", "yuv420p",
        "-r", str(FPS),
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-t", f"{elapsed:.3f}", "-movflags", "+faststart",
        str(out),
    ]

    out.parent.mkdir(parents=True, exist_ok=True)
    print(f"  rendering {out.name}  ({elapsed:.1f}s, {w}x{h}) ...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(res.stderr[-3000:], file=sys.stderr)
        sys.exit(f"ffmpeg failed on {out.name}")
    print(f"  done: {out}  ({out.stat().st_size / 1e6:.1f} MB)")


def main() -> None:
    ap = argparse.ArgumentParser(description="Build an episode animatic.")
    ap.add_argument("--episode", type=int, default=1)
    ap.add_argument("--ffmpeg", default=shutil.which("ffmpeg") or ".cache/bin/ffmpeg")
    ap.add_argument("--only", choices=["wide", "vertical"], help="render just one format")
    args = ap.parse_args()

    ep = EPISODES.get(args.episode)
    if ep is None:
        sys.exit(f"No shot list defined for episode {args.episode}")

    missing = [s.image for s in ep.shots if not (ROOT / s.image).exists()]
    missing += [l.audio for l in ep.lines if not (ROOT / l.audio).exists()]
    if missing:
        sys.exit("Missing assets:\n  " + "\n  ".join(missing))

    print(f"Building animatic for EP{ep.number:02d}")
    if args.only != "vertical":
        build(ep, False, args.ffmpeg, ROOT / "video" / f"EP{ep.number:02d}_animatic_1080p.mp4")
    if args.only != "wide":
        build(ep, True, args.ffmpeg, ROOT / "video" / f"EP{ep.number:02d}_short_vertical.mp4")


if __name__ == "__main__":
    main()
