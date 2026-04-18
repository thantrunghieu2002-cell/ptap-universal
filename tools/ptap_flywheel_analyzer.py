"""PTAP Flywheel Analyzer — Level 2 Semi-auto Learning Loop

Reads invocation logs, detects patterns, generates update proposals.
User reviews → approves → applies.

Usage:
    python -m _shared.tools.ptap.ptap_flywheel_analyzer --report
    python -m _shared.tools.ptap.ptap_flywheel_analyzer --propose
    python -m _shared.tools.ptap.ptap_flywheel_analyzer --since 7d
"""

from __future__ import annotations

import json
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional
import re

REPO_ROOT = Path(__file__).parent.parent.parent.parent.resolve()
PTAP_LOG = REPO_ROOT / ".claude" / ".ptap-log.jsonl"
PTAP_FEEDBACK_LOG = REPO_ROOT / ".claude" / ".ptap-feedback.jsonl"
SKILL_FILE = REPO_ROOT / ".claude" / "skills" / "ptap" / "SKILL.md"
TRAP_INDEX = REPO_ROOT / "_shared" / "tools" / "ptap" / "ptap_registry" / "trap_index_universal.yaml"
TAXONOMY = REPO_ROOT / "_shared" / "tools" / "ptap" / "ptap_registry" / "task_taxonomy.yaml"
PROPOSALS_DIR = REPO_ROOT / ".claude" / ".ptap-proposals"


# ═══════════════════════════════════════════════════════════
# Log loading
# ═══════════════════════════════════════════════════════════

def load_logs(since_days: Optional[int] = None) -> list[dict]:
    """Load all PTAP invocation logs, optionally filtered by recency."""
    if not PTAP_LOG.exists():
        return []

    logs = []
    cutoff = None
    if since_days:
        cutoff = datetime.now() - timedelta(days=since_days)

    with open(PTAP_LOG, encoding="utf-8") as f:
        for line in f:
            try:
                entry = json.loads(line)
                if cutoff:
                    ts = datetime.fromisoformat(entry.get("timestamp", "1970-01-01T00:00:00"))
                    if ts < cutoff:
                        continue
                logs.append(entry)
            except (json.JSONDecodeError, ValueError):
                continue
    return logs


def load_feedback() -> list[dict]:
    """Load user feedback entries (if any)."""
    if not PTAP_FEEDBACK_LOG.exists():
        return []
    entries = []
    with open(PTAP_FEEDBACK_LOG, encoding="utf-8") as f:
        for line in f:
            try:
                entries.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return entries


# ═══════════════════════════════════════════════════════════
# Analysis functions
# ═══════════════════════════════════════════════════════════

def analyze_task_distribution(logs: list[dict]) -> dict:
    """Distribution of task types + subtypes."""
    task_types = Counter()
    subtypes = Counter()
    projects = Counter()

    for log in logs:
        task_types[log.get("task_type", "unknown")] += 1
        if log.get("subtype"):
            subtypes[log["subtype"]] += 1
        if log.get("project"):
            projects[log["project"]] += 1

    return {
        "task_types": dict(task_types.most_common()),
        "subtypes": dict(subtypes.most_common()),
        "projects": dict(projects.most_common()),
    }


def analyze_confidence(logs: list[dict]) -> dict:
    """Classification confidence distribution."""
    buckets = {"high (>0.8)": 0, "medium (0.5-0.8)": 0, "low (<0.5)": 0}
    per_type = defaultdict(list)

    for log in logs:
        conf = log.get("classification_confidence", 0)
        per_type[log.get("task_type", "unknown")].append(conf)

        if conf > 0.8:
            buckets["high (>0.8)"] += 1
        elif conf >= 0.5:
            buckets["medium (0.5-0.8)"] += 1
        else:
            buckets["low (<0.5)"] += 1

    avg_per_type = {
        t: round(sum(confs) / len(confs), 2) if confs else 0
        for t, confs in per_type.items()
    }

    return {
        "buckets": buckets,
        "avg_confidence_by_type": avg_per_type,
        "low_confidence_task_types": [t for t, c in avg_per_type.items() if c < 0.5],
    }


def analyze_traps_surfaced(logs: list[dict]) -> dict:
    """Which traps surface most often."""
    trap_freq = Counter()
    for log in logs:
        for trap in log.get("traps_surfaced", []):
            trap_freq[trap] += 1
    return {
        "trap_frequency": dict(trap_freq.most_common(20)),
        "unique_traps": len(trap_freq),
    }


def analyze_outcomes(logs: list[dict]) -> dict:
    """Outcome distribution (skip vs completed vs failed)."""
    outcomes = Counter()
    for log in logs:
        outcomes[log.get("outcome", "unknown")] += 1
    return dict(outcomes.most_common())


def detect_recurring_errors(logs: list[dict], min_occurrences: int = 3) -> list[dict]:
    """Find recurring errors/patterns that appear ≥ min_occurrences."""
    error_counts = Counter()
    pattern_counts = Counter()

    for log in logs:
        for err in log.get("errors_discovered", []):
            error_counts[err] += 1
        for pat in log.get("new_patterns_detected", []):
            pattern_counts[pat] += 1

    candidates = []
    for err, count in error_counts.items():
        if count >= min_occurrences:
            candidates.append({
                "type": "recurring_error",
                "description": err,
                "count": count,
                "recommendation": "Propose new trap entry or mechanism update",
            })

    for pat, count in pattern_counts.items():
        if count >= min_occurrences:
            candidates.append({
                "type": "recurring_pattern",
                "description": pat,
                "count": count,
                "recommendation": "Consider promoting to formal trap/mechanism",
            })

    return candidates


def detect_classifier_weaknesses(logs: list[dict]) -> list[dict]:
    """Identify task types with low confidence → classifier needs work."""
    per_type = defaultdict(list)
    for log in logs:
        conf = log.get("classification_confidence", 0)
        per_type[log.get("task_type", "unknown")].append(conf)

    weaknesses = []
    for task_type, confs in per_type.items():
        if len(confs) < 3:
            continue  # need sample size
        avg = sum(confs) / len(confs)
        if avg < 0.5:
            weaknesses.append({
                "task_type": task_type,
                "avg_confidence": round(avg, 2),
                "invocation_count": len(confs),
                "recommendation": f"Classifier struggles with '{task_type}'. Add more keywords or examples.",
            })

    return weaknesses


def detect_user_overrides(logs: list[dict]) -> dict:
    """Track when user forces/skips → signal about classifier accuracy."""
    force_count = 0
    skip_count = 0
    for log in logs:
        meta = log.get("user_intent", {})
        if meta.get("force"):
            force_count += 1
        if meta.get("skip"):
            skip_count += 1
    return {
        "force_override_count": force_count,
        "skip_override_count": skip_count,
        "override_rate": round((force_count + skip_count) / max(len(logs), 1), 2),
    }


# ═══════════════════════════════════════════════════════════
# Report generation
# ═══════════════════════════════════════════════════════════

def generate_report(since_days: Optional[int] = None) -> str:
    """Generate human-readable markdown report."""
    logs = load_logs(since_days)
    feedback = load_feedback()

    if not logs:
        return "# PTAP Flywheel Report\n\n**No invocations logged yet.** Use `/ptap` or skill to start logging."

    lines = ["# PTAP Flywheel Report"]
    lines.append(f"\n**Generated**: {datetime.now().isoformat()}")
    period = f"last {since_days} days" if since_days else "all time"
    lines.append(f"**Period**: {period}")
    lines.append(f"**Total invocations**: {len(logs)}")
    lines.append(f"**User feedback entries**: {len(feedback)}")

    # Task distribution
    task_dist = analyze_task_distribution(logs)
    lines.append("\n## Task Distribution")
    lines.append("\n**By task type**:")
    for t, c in list(task_dist["task_types"].items())[:10]:
        lines.append(f"- `{t}`: {c}")
    if task_dist["subtypes"]:
        lines.append("\n**By subtype** (top 10):")
        for s, c in list(task_dist["subtypes"].items())[:10]:
            lines.append(f"- `{s}`: {c}")
    if task_dist["projects"]:
        lines.append("\n**By project**:")
        for p, c in task_dist["projects"].items():
            lines.append(f"- `{p}`: {c}")

    # Confidence
    conf = analyze_confidence(logs)
    lines.append("\n## Classification Confidence")
    lines.append(f"\n**Distribution**:")
    for bucket, count in conf["buckets"].items():
        pct = round(count / len(logs) * 100, 1)
        lines.append(f"- {bucket}: {count} ({pct}%)")
    if conf["low_confidence_task_types"]:
        lines.append(f"\n⚠️ **Low-confidence task types** (avg < 0.5): {conf['low_confidence_task_types']}")
        lines.append("→ Classifier needs more keywords / examples for these types")

    # Traps
    traps = analyze_traps_surfaced(logs)
    if traps["trap_frequency"]:
        lines.append(f"\n## Top Traps Surfaced ({traps['unique_traps']} unique)")
        for t, c in list(traps["trap_frequency"].items())[:10]:
            lines.append(f"- {t}: {c}x")

    # Outcomes
    outcomes = analyze_outcomes(logs)
    lines.append("\n## Outcomes")
    for o, c in outcomes.items():
        pct = round(c / len(logs) * 100, 1)
        lines.append(f"- `{o}`: {c} ({pct}%)")

    # Recurring errors
    recurring = detect_recurring_errors(logs)
    if recurring:
        lines.append("\n## ⚠️ Recurring Errors / Patterns (≥3 occurrences)")
        for r in recurring:
            lines.append(f"- **{r['type']}**: {r['description']} ({r['count']}x)")
            lines.append(f"  - → {r['recommendation']}")

    # Classifier weaknesses
    weaknesses = detect_classifier_weaknesses(logs)
    if weaknesses:
        lines.append("\n## ⚠️ Classifier Weaknesses")
        for w in weaknesses:
            lines.append(f"- `{w['task_type']}` (avg conf {w['avg_confidence']}, {w['invocation_count']} uses)")
            lines.append(f"  - → {w['recommendation']}")

    # User overrides
    overrides = detect_user_overrides(logs)
    if overrides["override_rate"] > 0:
        lines.append("\n## User Overrides")
        lines.append(f"- Force-PTAP count: {overrides['force_override_count']}")
        lines.append(f"- Skip-PTAP count: {overrides['skip_override_count']}")
        lines.append(f"- Override rate: {overrides['override_rate']}")
        if overrides["override_rate"] > 0.2:
            lines.append("  ⚠️ High override rate — classifier defaults may need tuning")

    # Feedback summary
    if feedback:
        lines.append("\n## User Feedback Summary")
        ratings = [f.get("rating") for f in feedback if f.get("rating")]
        if ratings:
            avg_rating = sum(ratings) / len(ratings)
            lines.append(f"- Average rating: {round(avg_rating, 2)}/5 ({len(ratings)} ratings)")
        comments = [f.get("comment") for f in feedback if f.get("comment")]
        if comments:
            lines.append(f"- Recent comments ({len(comments)}):")
            for c in comments[-5:]:
                lines.append(f"  - {c}")

    # Summary + recommendations
    lines.append("\n## Summary")
    total_issues = len(recurring) + len(weaknesses)
    if total_issues == 0:
        lines.append("✅ No systematic issues detected. PTAP functioning well.")
    else:
        lines.append(f"⚠️ {total_issues} improvement candidate(s) detected.")
        lines.append("Run `ptap_flywheel_analyzer.py --propose` to generate update proposals.")

    return "\n".join(lines)


# ═══════════════════════════════════════════════════════════
# Proposal generation
# ═══════════════════════════════════════════════════════════

def generate_proposals(since_days: Optional[int] = None) -> list[dict]:
    """Generate concrete update proposals based on analysis."""
    logs = load_logs(since_days)
    if not logs:
        return []

    proposals = []

    # Proposal type 1: New trap candidates from recurring errors
    recurring = detect_recurring_errors(logs)
    for r in recurring:
        proposals.append({
            "id": f"PROP-TRAP-{len(proposals)+1:03d}",
            "type": "new_trap",
            "severity": "MEDIUM",
            "rationale": f"{r['type']} occurred {r['count']}x (≥3 threshold)",
            "description": r["description"],
            "proposed_yaml": {
                "id": f"NEW-{datetime.now().strftime('%Y%m%d')}-{len(proposals)+1:03d}",
                "name": r["description"][:50],
                "severity": "MEDIUM",
                "description": r["description"],
                "prevention": "TBD — needs user specification",
                "applies_to_tasks": ["tbd"],
            },
            "action_required": "User review + specify prevention + applicability",
        })

    # Proposal type 2: Classifier improvement for low-confidence types
    weaknesses = detect_classifier_weaknesses(logs)
    for w in weaknesses:
        proposals.append({
            "id": f"PROP-CLASS-{len(proposals)+1:03d}",
            "type": "classifier_improvement",
            "severity": "MEDIUM",
            "rationale": f"Task type '{w['task_type']}' avg confidence {w['avg_confidence']} over {w['invocation_count']} uses",
            "proposed_action": (
                f"Add more keywords to task_taxonomy.yaml for '{w['task_type']}'. "
                f"Or add more examples to SKILL.md PART 18."
            ),
            "action_required": "User identify common phrasings of this task type",
        })

    # Proposal type 3: User override patterns
    overrides = detect_user_overrides(logs)
    if overrides["override_rate"] > 0.3:
        proposals.append({
            "id": f"PROP-OVERRIDE-{len(proposals)+1:03d}",
            "type": "override_tuning",
            "severity": "LOW",
            "rationale": f"Override rate {overrides['override_rate']} > 30% — defaults may be off",
            "proposed_action": "Review default auto-trigger threshold in skill PART 13",
            "action_required": "User review default depth per task type",
        })

    return proposals


def save_proposals(proposals: list[dict]) -> Path:
    """Save proposals to .claude/.ptap-proposals/ for review."""
    PROPOSALS_DIR.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    path = PROPOSALS_DIR / f"proposals-{ts}.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(proposals, f, ensure_ascii=False, indent=2)
    return path


# ═══════════════════════════════════════════════════════════
# CLI
# ═══════════════════════════════════════════════════════════

def _parse_since(s: str) -> Optional[int]:
    """Parse '7d', '30d' → integer days."""
    if not s:
        return None
    m = re.match(r"(\d+)d", s)
    if m:
        return int(m.group(1))
    try:
        return int(s)
    except ValueError:
        return None


def main():
    parser = argparse.ArgumentParser(description="PTAP Flywheel Analyzer")
    parser.add_argument("--report", action="store_true", help="Generate markdown report")
    parser.add_argument("--propose", action="store_true", help="Generate update proposals")
    parser.add_argument("--since", type=str, default=None, help="Filter: 7d, 30d, etc.")
    parser.add_argument("--output", type=str, default=None, help="Output file (default: stdout)")

    args = parser.parse_args()
    since_days = _parse_since(args.since) if args.since else None

    if args.propose:
        proposals = generate_proposals(since_days)
        if not proposals:
            print("No proposals generated — no significant patterns detected.")
            return
        path = save_proposals(proposals)
        print(f"Generated {len(proposals)} proposal(s) → {path}")
        print()
        for p in proposals:
            print(f"━━━ {p['id']} [{p['severity']}] ━━━")
            print(f"Type: {p['type']}")
            print(f"Rationale: {p['rationale']}")
            if "description" in p:
                print(f"Description: {p['description']}")
            if "proposed_action" in p:
                print(f"Proposed action: {p['proposed_action']}")
            print(f"Action required: {p['action_required']}")
            print()

    elif args.report or (not args.propose):
        report = generate_report(since_days)
        if args.output:
            Path(args.output).write_text(report, encoding="utf-8")
            print(f"Report written to {args.output}")
        else:
            print(report)


if __name__ == "__main__":
    main()
