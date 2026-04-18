---
description: Review PTAP flywheel — analyze invocation logs, detect patterns, propose updates. Weekly/monthly review command.
argument-hint: [--since 7d|30d] or omit for all time
allowed-tools: [Bash, Read]
---

# /ptap-review — PTAP Flywheel Review

Trigger weekly/monthly to analyze PTAP usage and propose improvements.

## Steps

### Step 1: Generate analysis report

```bash
cd "$CLAUDE_PROJECT_DIR" && python -m _shared.tools.ptap.ptap_flywheel_analyzer --report $ARGUMENTS
```

Output: markdown report showing:
- Task distribution (by type, subtype, project)
- Classification confidence (high/medium/low)
- Traps surfaced frequency
- Outcomes (skip vs completed)
- Recurring errors/patterns
- Classifier weaknesses
- User override rates

### Step 2: Read report carefully

Review for:
- Unexpected task type distribution
- Low-confidence types (classifier needs work)
- Recurring errors (potential new traps)
- High override rate (defaults need tuning)

### Step 3: Generate update proposals (if issues found)

```bash
cd "$CLAUDE_PROJECT_DIR" && python -m _shared.tools.ptap.ptap_flywheel_analyzer --propose $ARGUMENTS
```

Output: JSON file in `.claude/.ptap-proposals/proposals-<timestamp>.json`

Each proposal has:
- `id`: unique identifier
- `type`: new_trap / classifier_improvement / override_tuning
- `severity`: LOW / MEDIUM / HIGH
- `rationale`: why propose
- `proposed_action` or `proposed_yaml`: what to change
- `action_required`: what user needs to do

### Step 4: Review proposals with user

Present proposals one by one:
- Show ID, severity, rationale
- Show proposed change
- Ask user: **Approve / Reject / Modify**

For approved proposals:
- If `new_trap`: User fills in prevention + applicability → edit `trap_index_universal.yaml`
- If `classifier_improvement`: User provides keywords/examples → edit `task_taxonomy.yaml` or SKILL.md PART 18
- If `override_tuning`: User reviews PART 13 depth defaults → edit SKILL.md

### Step 5: Apply changes

For each approved proposal:

1. Read current file (`trap_index_universal.yaml`, `task_taxonomy.yaml`, or `SKILL.md`)
2. Show diff preview to user
3. Apply edit (with user confirmation)
4. Bump version in SKILL.md header
5. Log change in handoff

### Step 6: Archive proposals

Move reviewed proposals to `.claude/.ptap-proposals/archive/<timestamp>/` with decisions appended.

## Report + Proposals Schedule

**Recommended**:
- Weekly quick review: `/ptap-review --since 7d`
- Monthly deep review: `/ptap-review --since 30d`
- Quarterly: `/ptap-review` (all time) + Charter review

**Automatic**: Could add cron / scheduled-task for auto-generation. Currently manual trigger.

## Integration with ecosystem

- Logs from: `.claude/.ptap-log.jsonl` (invocations) + `.claude/.ptap-feedback.jsonl` (ratings)
- Proposals to: `.claude/.ptap-proposals/*.json`
- Archives to: `.claude/.ptap-proposals/archive/`
- Updates: `trap_index_universal.yaml`, `task_taxonomy.yaml`, `SKILL.md`
- Links to: PTAP Charter, Strategic Roadmap flywheel principle

## Example output

```
# PTAP Flywheel Report

**Generated**: 2026-05-01T10:00:00
**Period**: last 7 days
**Total invocations**: 42

## Task Distribution
**By task type**:
- deliverable_build: 18
- deliverable_fix: 10
- analysis: 8
...

## ⚠️ Recurring Errors
- **recurring_error**: enrich_from_v6 pattern missed (3x)
  → Propose new trap entry

## ⚠️ Classifier Weaknesses
- `project_onboarding` (avg conf 0.35, 5 uses)
  → Add more keywords
```

## Anti-patterns

- ❌ Run review without reading output
- ❌ Auto-apply proposals without user approval
- ❌ Skip feedback entries (user ratings are gold)
- ❌ Archive proposals without recording decision
