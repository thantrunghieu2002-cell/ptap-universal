"""PTAP Log Helper — Easy invocation logging for skill usage.

When skill/slash command invoked, agent can call this to log:
    python -m _shared.tools.ptap.ptap_log_helper \
        --task-type deliverable_build \
        --subtype d5_dashboard_guide \
        --project thanhyen \
        --outcome completed

Or for feedback:
    python -m _shared.tools.ptap.ptap_log_helper feedback \
        --rating 4 \
        --comment "classified correctly, briefing helpful"
"""

from __future__ import annotations

import json
import argparse
import sys
from datetime import datetime
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent.parent.parent.resolve()
PTAP_LOG = REPO_ROOT / ".claude" / ".ptap-log.jsonl"
PTAP_FEEDBACK = REPO_ROOT / ".claude" / ".ptap-feedback.jsonl"


def log_invocation(
    task_type: str = "unknown",
    subtype: str = None,
    project: str = None,
    confidence: float = 0.0,
    layers_executed: list = None,
    traps_surfaced: list = None,
    outcome: str = "completed",
    errors: list = None,
    patterns: list = None,
    user_force: bool = False,
    user_skip: bool = False,
    task_preview: str = "",
):
    """Log a PTAP invocation."""
    PTAP_LOG.parent.mkdir(parents=True, exist_ok=True)

    entry = {
        "timestamp": datetime.now().isoformat(),
        "task_type": task_type,
        "subtype": subtype,
        "project": project,
        "classification_confidence": confidence,
        "layers_executed": layers_executed or [],
        "traps_surfaced": traps_surfaced or [],
        "outcome": outcome,
        "errors_discovered": errors or [],
        "new_patterns_detected": patterns or [],
        "user_intent": {
            "force": user_force,
            "skip": user_skip,
        },
        "task_preview": task_preview[:100] if task_preview else "",
    }

    with open(PTAP_LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    return entry


def log_feedback(rating: int = None, comment: str = "", task_type: str = None):
    """Log user feedback on PTAP quality."""
    PTAP_FEEDBACK.parent.mkdir(parents=True, exist_ok=True)

    entry = {
        "timestamp": datetime.now().isoformat(),
        "rating": rating,
        "comment": comment,
        "task_type": task_type,
    }

    with open(PTAP_FEEDBACK, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    return entry


def main():
    parser = argparse.ArgumentParser(description="PTAP Log Helper")
    subparsers = parser.add_subparsers(dest="mode")

    # Invocation logging
    inv = subparsers.add_parser("log", help="Log PTAP invocation")
    inv.add_argument("--task-type", default="unknown")
    inv.add_argument("--subtype", default=None)
    inv.add_argument("--project", default=None)
    inv.add_argument("--confidence", type=float, default=0.0)
    inv.add_argument("--outcome", default="completed")
    inv.add_argument("--traps", nargs="*", default=[])
    inv.add_argument("--errors", nargs="*", default=[])
    inv.add_argument("--user-force", action="store_true")
    inv.add_argument("--user-skip", action="store_true")
    inv.add_argument("--preview", default="")

    # Feedback logging
    fb = subparsers.add_parser("feedback", help="Log user feedback")
    fb.add_argument("--rating", type=int, default=None)
    fb.add_argument("--comment", default="")
    fb.add_argument("--task-type", default=None)

    args = parser.parse_args()

    if args.mode == "log":
        entry = log_invocation(
            task_type=args.task_type,
            subtype=args.subtype,
            project=args.project,
            confidence=args.confidence,
            traps_surfaced=args.traps,
            outcome=args.outcome,
            errors=args.errors,
            user_force=args.user_force,
            user_skip=args.user_skip,
            task_preview=args.preview,
        )
        print(f"Logged: {entry['task_type']}/{entry.get('subtype') or '-'} at {entry['timestamp']}")
    elif args.mode == "feedback":
        entry = log_feedback(
            rating=args.rating,
            comment=args.comment,
            task_type=args.task_type,
        )
        print(f"Feedback recorded: rating={entry.get('rating')}, comment={entry['comment'][:60]}")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
