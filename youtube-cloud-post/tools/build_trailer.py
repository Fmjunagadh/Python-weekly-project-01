#!/usr/bin/env python3
"""
build_trailer.py
================

Assembles the 60-second channel trailer animatic from the still artwork in
`youtube-cloud-post/assets/` plus the recorded narration in `youtube-cloud-post/audio/`.

Each shot gets a slow Ken Burns move (a gentle push-in or pull-out), shots are
cross-faded together, and the whole thing is laid against the trailer voiceover.
The result is a real, watchable 1920x1080 MP4 - the animatic you show people
before a single frame is animated.

Requires ffmpeg on PATH (or pass --ffmpeg /path/to/ffmpeg).

    python youtube-cloud-post/tools/build_trailer.py
    python youtube-cloud-post/tools/build_trailer.py --ffmpeg /tmp/ffmpeg
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "video" / "EP00_channel_trailer_animatic.mp4"
NARRATION = ROOT / "audio" / "trailer_narration_full.mp3"

W, H, FPS = 1920, 1080, 30
XFADE = 0.6  # seconds of cross-fade between shots


@dataclass
class Shot:
    image: str
    seconds: float
    move: str  # "in", "out", "left", "right"
    note: str


# Timed against the narration in episodes/EP00_channel_trailer.md
SHOTS = [
    Shot("assets/keyart/cloud_valley_keyart.png", 6.0, "left",
         "High above the clouds, there's a village where the post is always late."),
    Shot("assets/shots/trailer_02_tashi_doorway.jpg", 5.0, "in",
         "This is Tashi. He's the postman."),
    Shot("assets/shots/EP01_05_sock_sky.jpg", 4.5, "out",
         "And this is Tara. She's five. She helps."),
    Shot("assets/shots/EP03_05_noodle_ride.jpg", 3.5, "right", "Chaos montage 1"),
    Shot("assets/shots/EP02_05_bell_wave.jpg", 3.5, "in", "Chaos montage 2"),
    Shot("assets/shots/EP05_05_yak_wave.jpg", 3.5, "left", "Chaos montage 3"),
    Shot("assets/shots/EP07_05_cloud_fish.jpg", 4.5, "in",
         "Somehow, every single parcel still arrives."),
    Shot("assets/shots/EP08_05_lantern_liftoff.jpg", 4.5, "out",
         "Just... not the way anybody planned."),
    Shot("assets/shots/EP01_06_granny_socks.jpg", 4.0, "in", "The turn - the mishap is the gift"),
    Shot("assets/shots/trailer_08_asleep.jpg", 5.0, "in",
         "Almost no words. No scary bits. A very small girl and a very large friend."),
    Shot("assets/brand/logo.png", 5.0, "none", "Logo card - new delivery every Friday"),
]


def ken_burns(index: int, shot: Shot) -> str:
    """Build the scale + zoompan filter chain for one still."""
    frames = max(int(round(shot.seconds * FPS)), 1)
    # Oversample so the zoom stays sharp, then crop back to 1920x1080.
    base = (
        f"[{index}:v]scale={W * 2}:{H * 2}:force_original_aspect_ratio=increase,"
        f"crop={W * 2}:{H * 2},setsar=1"
    )
    if shot.move == "in":
        z, x, y = "min(1.0+0.00035*on,1.12)", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    elif shot.move == "out":
        z, x, y = "max(1.12-0.00035*on,1.0)", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    elif shot.move == "left":
        z, x, y = "1.10", "(iw-iw/zoom)*(on/{f})".format(f=frames), "ih/2-(ih/zoom/2)"
    elif shot.move == "right":
        z, x, y = "1.10", "(iw-iw/zoom)*(1-on/{f})".format(f=frames), "ih/2-(ih/zoom/2)"
    else:  # static card, very slight drift so it doesn't look frozen
        z, x, y = "min(1.0+0.00012*on,1.04)", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"

    return (
        f"{base},zoompan=z='{z}':x='{x}':y='{y}':d={frames}:s={W}x{H}:fps={FPS},"
        f"format=yuv420p[v{index}]"
    )


def build_filtergraph() -> tuple[str, str]:
    parts = [ken_burns(i, s) for i, s in enumerate(SHOTS)]

    # Chain the cross-fades. Each xfade shortens the timeline by XFADE seconds.
    prev, elapsed = "v0", SHOTS[0].seconds
    for i in range(1, len(SHOTS)):
        offset = elapsed - XFADE
        label = f"x{i}"
        parts.append(
            f"[{prev}][v{i}]xfade=transition=fade:duration={XFADE}:offset={offset:.3f}[{label}]"
        )
        prev = label
        elapsed = offset + SHOTS[i].seconds  # xfade overlaps, so the timeline shortens

    # Gentle fade up from black and out to black at the end.
    parts.append(f"[{prev}]fade=t=in:st=0:d=0.8,fade=t=out:st={elapsed - 1.0:.3f}:d=1.0[vout]")
    return ";".join(parts), f"{elapsed:.3f}"


def main() -> None:
    ap = argparse.ArgumentParser(description="Build the channel trailer animatic.")
    ap.add_argument("--ffmpeg", default=shutil.which("ffmpeg") or "ffmpeg")
    ap.add_argument("--out", default=str(OUT))
    args = ap.parse_args()

    missing = [s.image for s in SHOTS if not (ROOT / s.image).exists()]
    if missing:
        sys.exit("Missing artwork:\n  " + "\n  ".join(missing))

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    graph, total = build_filtergraph()

    cmd = [args.ffmpeg, "-y"]
    for shot in SHOTS:
        cmd += ["-loop", "1", "-t", str(shot.seconds), "-i", str(ROOT / shot.image)]
    cmd += ["-i", str(NARRATION)]

    cmd += [
        "-filter_complex", graph,
        "-map", "[vout]",
        "-map", f"{len(SHOTS)}:a",
        "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-pix_fmt", "yuv420p",
        "-r", str(FPS),
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-af", "adelay=700|700,loudnorm=I=-14:TP=-1:LRA=11",
        "-t", total,
        "-movflags", "+faststart",
        str(out),
    ]

    print(f"Building {total}s trailer -> {out}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(result.stderr[-3000:], file=sys.stderr)
        sys.exit("ffmpeg failed")
    print(f"Done: {out}  ({out.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
