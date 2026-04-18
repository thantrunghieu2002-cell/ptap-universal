---
description: Run Pre-Task Activation Protocol — classify task, surface traps/blindspots, plan verification. Full 7-layer orchestration adapted to task complexity.
argument-hint: [task description]
allowed-tools: [Bash, Read]
---

# /ptap — Pre-Task Activation Protocol

Invoke PTAP before starting a significant task.

## Execution

Read the task description from `$ARGUMENTS`. If empty, ask user: "PTAP for what task? Describe briefly."

### Primary: LLM-native application

Load the PTAP skill content from `.claude/skills/ptap/SKILL.md` and apply the full universe:

1. Classify task (semantic understanding)
2. Surface blindspots + clarifying questions
3. Define quality contract (for deliverable tasks)
4. Retrieve relevant traps and cases
5. Force methodology decisions
6. Plan verification gates
7. Calibrate confidence (V1-V7)
8. Output briefing adapted to task complexity

### Logging

Log invocation to enable flywheel:

```bash
python -m ptap.log_helper log \
  --task-type <classified> \
  --subtype <sub_or_omit> \
  --project <context_or_omit> \
  --confidence <0.0-1.0> \
  --outcome completed \
  --preview "$ARGUMENTS"
```

### After briefing

1. **Read briefing carefully** — don't dump, apply
2. **Check for blocking items** — if any HIGH/CRITICAL anti-pattern, WARN user
3. **Surface top 3-5 clarifying questions** — not all, the most important
4. **Note verification plan** — commit to gates
5. **Apply V1-V7 metacognition** throughout subsequent work
6. **Respect Charter principles** — interaction abundance, metacognition, unknown unknowns

## Reference

- **Charter**: `CHARTER.md` — philosophical foundation
- **Skill**: `.claude/skills/ptap/SKILL.md` — detailed universe
- **Templates**: `templates/` — customize for your domain

## Examples

```
/ptap build dashboard for client X

/ptap fix bug in payment processor

/ptap research best practices for data modeling

/ptap audit quality of Q1 reports
```

## Adaptive depth

- **Trivial/conversational** → Brief, no full briefing
- **Analysis/research** → Medium depth, clarify scope
- **Deliverable/fix/audit** → Full briefing
- **Crisis/high-stakes** → Maximum rigor, multiple verification gates

## Integration with skill + keyword paths

- This command: explicit user invocation via `/ptap`
- Skill: agent auto-invokes when keywords match
- Keyword: user types "ptap" / "strict mode" / "full briefing" inline

All paths call the same logic — same 7-layer processing, same briefing discipline.
