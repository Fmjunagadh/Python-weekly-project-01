"""
Weekly Project 01 - AI-Powered Daily Task Manager
==================================================
Uses Anthropic Claude API to help organize daily tasks
into completed and incomplete categories with smart suggestions.

Author: Your Name
Date: 2026-04-07
"""

import anthropic
import json
from datetime import date


# ─────────────────────────────────────────────
# Anthropic Client Setup
# ─────────────────────────────────────────────
client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from environment


# ─────────────────────────────────────────────
# AI Helper Functions
# ─────────────────────────────────────────────

def ai_suggest_tasks(topic: str) -> list[str]:
    """Use Claude to suggest tasks for a given topic/goal."""
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=500,
        messages=[
            {
                "role": "user",
                "content": (
                    f"Suggest 5 realistic daily tasks for someone working on: '{topic}'. "
                    "Return ONLY a JSON array of short task strings, no explanation. "
                    "Example: [\"Task 1\", \"Task 2\", \"Task 3\"]"
                ),
            }
        ],
    )
    raw = message.content[0].text.strip()
    # Strip markdown fences if present
    raw = raw.replace("```json", "").replace("```", "").strip()
    return json.loads(raw)


def ai_analyze_day(completed: list[str], incomplete: list[str]) -> str:
    """Use Claude to give a motivational end-of-day summary."""
    prompt = (
        f"A user finished their workday. "
        f"Completed tasks: {completed}. "
        f"Incomplete tasks: {incomplete}. "
        "Give a brief (3-4 sentences), encouraging yet honest daily review. "
        "Mention what went well and one actionable tip for tomorrow."
    )
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=300,
        messages=[{"role": "user", "content": prompt}],
    )
    return message.content[0].text.strip()


# ─────────────────────────────────────────────
# Core Task Manager Logic
# ─────────────────────────────────────────────

def create_checklist() -> list[str]:
    """
    Create today's task checklist.
    Option 1: Enter tasks manually.
    Option 2: Let AI suggest tasks based on a goal.
    """
    print("\n╔══════════════════════════════════╗")
    print("║   📋  CREATE TODAY'S CHECKLIST   ║")
    print("╚══════════════════════════════════╝")
    print("\n[1] Enter tasks manually")
    print("[2] Get AI-suggested tasks")

    choice = input("\nChoose an option (1 or 2): ").strip()

    if choice == "2":
        topic = input("What are you working on today? (e.g. Python project, fitness, studies): ").strip()
        print("\n🤖 Asking Claude for task suggestions...")
        try:
            tasks = ai_suggest_tasks(topic)
            print("\n✅ AI suggested these tasks:")
            for i, task in enumerate(tasks, 1):
                print(f"   {i}. {task}")
            confirm = input("\nUse these tasks? (yes/no): ").strip().lower()
            if confirm in ("yes", "y"):
                return tasks
        except Exception as e:
            print(f"⚠️  AI suggestion failed ({e}). Switching to manual entry.")

    # Manual entry fallback
    tasks = []
    print("\nEnter your tasks one by one. Press Enter on an empty line when done.")
    while True:
        task = input(f"  Task {len(tasks) + 1}: ").strip()
        if not task:
            if not tasks:
                print("  ⚠️  Please enter at least one task.")
                continue
            break
        tasks.append(task)

    return tasks


def review_tasks(checklist: list[str]) -> tuple[list[str], list[str]]:
    """
    End-of-day review: mark each task as done or not done.
    Returns (completed_tasks, incomplete_tasks).
    """
    completed_tasks = []
    incomplete_tasks = []

    print("\n╔══════════════════════════════════╗")
    print("║   🌙  END-OF-DAY TASK REVIEW    ║")
    print("╚══════════════════════════════════╝")
    print("\nFor each task, enter  'y' (done) or 'n' (not done):\n")

    for task in checklist:
        while True:
            status = input(f"  ✔ '{task}'  →  Done? (y/n): ").strip().lower()
            if status in ("y", "yes"):
                completed_tasks.append(task)
                break
            elif status in ("n", "no"):
                incomplete_tasks.append(task)
                break
            else:
                print("    Please enter 'y' or 'n'.")

    return completed_tasks, incomplete_tasks


def display_summary(checklist: list[str], completed_tasks: list[str], incomplete_tasks: list[str]) -> None:
    """Print a formatted summary of the day's tasks."""
    today = date.today().strftime("%A, %B %d %Y")

    print("\n" + "═" * 45)
    print(f"  📅  DAILY TASK SUMMARY — {today}")
    print("═" * 45)

    print(f"\n  Total tasks planned : {len(checklist)}")
    print(f"  ✅ Completed        : {len(completed_tasks)}")
    print(f"  ❌ Incomplete       : {len(incomplete_tasks)}")

    if completed_tasks:
        print("\n  ── COMPLETED TASKS ──────────────────")
        for task in completed_tasks:
            print(f"    ✅  {task}")

    if incomplete_tasks:
        print("\n  ── INCOMPLETE TASKS (carry forward) ─")
        for task in incomplete_tasks:
            print(f"    ⏳  {task}")

    print()


def save_to_file(checklist: list[str], completed_tasks: list[str], incomplete_tasks: list[str], analysis: str) -> None:
    """Save the day's report to a text file."""
    today = date.today().isoformat()
    filename = f"task_report_{today}.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"Daily Task Report — {today}\n")
        f.write("=" * 40 + "\n\n")
        f.write(f"Tasks Planned : {len(checklist)}\n")
        f.write(f"Completed     : {len(completed_tasks)}\n")
        f.write(f"Incomplete    : {len(incomplete_tasks)}\n\n")

        f.write("COMPLETED TASKS:\n")
        for task in completed_tasks:
            f.write(f"  [x] {task}\n")

        f.write("\nINCOMPLETE TASKS:\n")
        for task in incomplete_tasks:
            f.write(f"  [ ] {task}\n")

        f.write("\nAI DAILY ANALYSIS:\n")
        f.write(analysis + "\n")

    print(f"\n  💾 Report saved to: {filename}")


# ─────────────────────────────────────────────
# Main Program
# ─────────────────────────────────────────────

def main():
    print("\n" + "█" * 45)
    print("  🧠  AI-Powered Daily Task Manager")
    print("       Weekly Project 01 — Python + AI")
    print("█" * 45)

    # Step 1: Create the day's checklist
    checklist = create_checklist()

    print(f"\n  📌 {len(checklist)} tasks added to today's checklist!")

    # Step 2: Simulate or do end-of-day review
    input("\n  [Press Enter when you're ready for the end-of-day review...] ")
    completed_tasks, incomplete_tasks = review_tasks(checklist)

    # Step 3: Display summary
    display_summary(checklist, completed_tasks, incomplete_tasks)

    # Step 4: AI analysis
    print("  🤖 Getting AI analysis of your day...")
    try:
        analysis = ai_analyze_day(completed_tasks, incomplete_tasks)
        print("\n  ── AI DAILY ANALYSIS ────────────────")
        print(f"  {analysis}\n")
    except Exception as e:
        analysis = "AI analysis unavailable."
        print(f"  ⚠️  Could not get AI analysis: {e}")

    # Step 5: Save report
    save_to_file(checklist, completed_tasks, incomplete_tasks, analysis)

    print("  🎯 Great work today! See you tomorrow.\n")


if __name__ == "__main__":
    main()
