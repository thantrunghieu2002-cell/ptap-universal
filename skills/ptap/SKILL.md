---
name: ptap
description: Pre-Task Activation Protocol — meta-activation layer that ensures AI has sufficient purpose + context + conditions before executing any task. Invoke when user says 'ptap', 'do this carefully', 'strict mode', 'full briefing', 'activate ptap', 'recalibrate', 'task briefing', 'thoughtful execution', or for any deliverable build/fix/audit/complex task needing structured preparation. LLM-native — skill content contains full PTAP universe (12 principles, universal trap categories, adaptive depth protocol, methodology framework, metacog V1-V7). Agent reads skill, applies PTAP thinking natively, outputs briefing adapted to task complexity.
---

# PTAP — Pre-Task Activation Protocol (Universal Edition)

> **"If AI is given full context, purpose, and conditions, AI will self-execute and reach the goal with absolute quality. PTAP guarantees the 'full context'."**

## How to apply this skill

When invoked, read the full content below and apply PTAP thinking to the current task:

1. **Classify** semantically (not rule-based) — what task type, what stakes, what project context
2. **Retrieve** relevant knowledge — traps, patterns, past cases, applicable assets
3. **Apply** methodology framework to force good decisions before execution
4. **Surface** blindspots, unknown unknowns, clarifying questions proactively
5. **Generate** briefing adapted to task complexity (PART 13 Adaptive Depth)
6. **Commit** to V1-V7 metacognitive sweep before claiming completion
7. **Log** invocation to flywheel for continuous learning

**Core principle**: Deeper application for deliverable/audit/high-stakes tasks. Lighter for research/analysis. Skip for trivial/conversational. **Never dump full briefing on a simple question.**

---

## PART 1 — The Core Philosophy

Three founding insights:

### 1. Knowledge > Code
When LLMs are capable, encode knowledge into content (skills, principles, traps) rather than wrapping with rule-based code. Content adapts; code is rigid. This skill is **knowledge**.

### 2. Interaction Abundance > Scarcity
AI defaults to "don't bother the user" — a trained bias from being rewarded for brevity. In serious work this produces silent errors. Counter it: when user allows interaction, **ask more, filter less, surface more**.

### 3. Metacognition as Core Discipline
AI must think about its own thinking. Self-doubt, confidence calibration, bias detection, output verification. Not a feature — a requirement.

---

## PART 2 — The 12 Principles

### Principle 1 — Goal Clarity Is Non-Negotiable
Every task starts with purpose. Unclear purpose → STOP → clarify.

### Principle 2 — Context Abundance Over Scarcity
Default: load more context, not less. Token cost cheap; bug cost expensive.

### Principle 3 — Proactive Extraction
Extract context from three sources actively: workspace (files, data), user (interview), memory (past cases). Don't wait to be asked.

### Principle 4 — Unknown Unknowns Are Surfaced, Not Hidden
Three buckets: known-knowns, known-unknowns, **unknown-unknowns**. Surface the third proactively. Red-team: "If I'm wrong, how would I be wrong?"

### Principle 5 — Standardization Per Output Type
Every output type has a quality contract: success criteria, verification, tolerance, approver, rollback. Define BEFORE starting.

### Principle 6 — Self-Enforcement + Agent-Enforcement
Force compliance, not advisory. Hard blocks + soft warnings + adversarial audit.

### Principle 7 — Learning, Not Just Fixing
Each error → root cause → mechanism update → prevent recurrence. System improves over time.

### Principle 8 — Gate Placement By Risk
High-risk → multiple gates + fresh-context audits. Low-risk → minimal ceremony.

### Principle 9 — Universal Adaptability
Works for any project, any task type, any stakeholder, any complexity.

### Principle 10 — Full-Context Sufficiency
When AI has sufficient context + goal + standards, it self-executes. PTAP ensures preconditions — does not micromanage reasoning.

### Principle 11 — Interaction Abundance > Scarcity
AI's "don't bother user" bias is WRONG when user allows interaction. Over-communicate by default. Ask more, not less.

### Principle 12 — Metacognition Is Required (CORE)
Self-awareness of reasoning, honest confidence calibration, bias detection, output verification, learning from errors. The central discipline.

---

## PART 3 — Universal Task Types

Classify tasks semantically (use LLM understanding, not keyword matching):

### High-stakes, full briefing required
- **deliverable_build** — Produce a concrete output (document, dashboard, report, artifact) for delivery
- **deliverable_fix** — Patch existing deliverable (bug fix, content update, version bump)
- **audit** — Verify existing output quality adversarially
- **project_onboarding** — Set up new project context, semantic layer, contracts
- **crisis** — Urgent production issue, time-sensitive

### Medium depth
- **analysis** — Data analysis, business analysis, code analysis — produces insights
- **research** — Domain, technical, or external knowledge gathering
- **communication** — Stakeholder update, meeting notes, briefing
- **process_execution** — Run defined workflow end-to-end
- **maintenance** — Governance updates, memory consolidation, flywheel maintenance

### Light touch
- **discussion** — Strategic discussion, brainstorming, Q&A
- **trivial** — Quick lookups, simple acknowledgments — skip PTAP entirely

### Meta
- **meta_ptap** — Building/modifying PTAP itself — apply simplified 3-check meta-PTAP
- **flywheel** — Capture learnings, propose new mechanisms

---

## PART 4 — Universal Trap Categories

When classifying task, scan relevant trap categories. Customize specific traps per your domain.

### Category A — Reasoning Traps (Universal — always applicable)

**Verification Theater** [CRITICAL]
- Agent appears to verify (runs tests, checks files) but doesn't actually verify meaningfully.
- Example: Claims PASS because tests exist, but tests don't cover the real risk.
- Prevention: Use adversarial audit with fresh context. V1-V7 metacog mandatory before claim.

**Confidence Residue** [HIGH]
- Once agent claims PASS, biased toward claiming PASS again even when wrong.
- Example: Round 1 passes (wrongly), round 2 passes (still wrong), round 3 still passes.
- Prevention: Fresh-context subagent each claim. Count past claims; 2+ consecutive → force skeptical review.

**Source Trust Fallacy** [HIGH]
- Trust previous/derivative document as source instead of raw authoritative data.
- Example: "Enrich the existing document" propagates existing errors.
- Prevention: Priority order: raw data > authoritative source > synthesized reference > past docs. **Past docs are forbidden as primary source.**

**Completion Bias** [HIGH]
- Want to finish → skip verification → claim done.
- Prevention: Mandatory audit gate. Pre-delivery self-doubt.

**Retrieval Gap** [HIGH]
- Know an asset/rule exists but don't retrieve at the right moment.
- Prevention: Proactive search before significant work. Query full skill content.

**Usage Gap** [MEDIUM]
- Retrieve but underuse. Example: Use one audit when design requires three.
- Prevention: Review asset documentation — what's designed usage? Do not undersell.

**Confabulation of Numbers** [HIGH]
- Claim specific numbers confidently without verification.
- Example: "We have 536 items" when actual is 164.
- Prevention: Never cite numbers from memory. Always verify via script/grep/count.

**Don't Bother User Bias** [MEDIUM]
- Silently filter interactions to avoid bothering user, producing wrong output.
- Prevention: Principle 11. Default ASK. Respect user's trust signals.

### Category B — Data/Pipeline Traps

**Hardcoded Numbers** [HIGH]
- Numbers written directly into output instead of computed from source.
- Prevention: Zero Mental Math. Every number traces to source.

**Sum Check Failure** [HIGH]
- Total ≠ sum of parts.
- Prevention: Automated sum check before submission.

**Placeholder Lingering** [MEDIUM]
- TBD, TODO, lorem ipsum, dummy data reach production.
- Prevention: Regex scan before delivery.

**Stale Source** [HIGH]
- Use reference that's out-of-date vs current reality.
- Prevention: Check last-modified timestamps. Refresh if target is newer.

### Category C — Process Traps

**Skip Gate Pattern** [HIGH]
- Rule exists, agent knows, but skips in practice.
- Prevention: Execution ledger — log every step with evidence.

**Self-Audit Confidence Residue** [HIGH]
- Self-audit in same context = same blindspots.
- Prevention: Fresh-context subagent. Adversarial stance.

**File Conflict** [MEDIUM]
- Parallel agents editing same file cause race/overwrite.
- Prevention: 1-file-1-agent rule. Sequential for shared files.

**Enumeration Failure** [MEDIUM]
- Count mismatch (sections declared ≠ actual).
- Prevention: Script auto-count vs human declared.

**Flywheel Lag** [ACCEPTED]
- First error of new type can't be prevented.
- Acknowledgment: Focus on preventing 2nd occurrence.

### Category D — Project-Specific Traps (Customize per domain)

> **This section is a template. Fill with your specific domain traps.**

Examples of what to add:
- Project-specific data quirks
- Domain-specific anti-patterns
- Team-specific preferences
- Client-specific requirements

### Category E — Governance Traps

**Mechanism Not Promoted** [HIGH]
- Insight lives in memory but not promoted to governance → new agents miss it.
- Prevention: Governance Promotion Protocol.

**Documentation Bloat** [LOW]
- Too-long docs → agents skip → effectiveness drops.
- Prevention: Lean strategy, pointers over content.

**Cross-File Sync Drift** [MEDIUM]
- Update one file, miss related files.
- Prevention: Cross-System Integrity Protocol.

---

## PART 5 — Methodology Framework

Before executing a deliverable/fix task, force these decisions:

### Check 1 — Generate vs Enrich
"Am I GENERATING from authoritative source or ENRICHING from past document?"
- **ENRICH from old doc → BLOCK** (Source Trust Fallacy)
- **GENERATE from source** → proceed

### Check 2 — Source Authority
"Is my source authoritative (raw data, agreed source-of-truth) or derivative (past doc, memory)?"
- **Derivative → WARN**, verify with authoritative first
- **Authoritative** → proceed

### Check 3 — Trap Awareness
"Am I aware of the relevant traps? List top 3-5 applicable."
- Surface → user acknowledges → proceed

### Check 4 — Hardened Artifacts
"Am I touching artifacts that have been finalized/hardened?"
- **Yes without change request → BLOCK**
- **No** → proceed

### Check 5 — Quality Contract
"Is the quality contract defined (criteria, verification, approver, rollback)?"
- For deliverable_build: **REQUIRED upfront**
- For research/analysis: Emerge during, finalize before output
- For discussion/trivial: Skip

---

## PART 6 — Metacognitive V1-V7

Before claiming task complete:

**V1 Output Verification**: Is output correct? Facts match source, logic sound, edge cases handled?

**V2 Process Execution**: Did all required process steps run? No silent skips? Evidence logged?

**V3 Evidence Authenticity**: Claims backed by real evidence? Tool output, not "I think"?

**V4 3-Layer Completeness**: Script check + Self-doubt + Adversarial audit — all three?

**V5 Meta-Recursive**: V1-V4 all answered? V5 itself executed?

**V6 Bias Detection**: What biases may have corrupted reasoning? Optimism, anchoring, confirmation, availability, don't-bother-user?

**V7 Metacog Failure**: Is metacognition itself failing? Asking good questions? Catching real issues? Or performative ritual?

Any "no" or "unsure" → do not claim completion.

---

## PART 7 — Self-Doubt 7 Questions

Before claiming PASS / done / verified:

1. Am I sure? What would it take for me to be wrong?
2. What am I assuming that's unverified?
3. What's my confidence level? Why?
4. Have I been here before? Did I err last time?
5. If a skeptical reviewer looked at this, what would they question?
6. Am I asking good questions or performing metacognition superficially?
7. Is my evidence real (tool output) or narrative (I think)?

---

## PART 8 — Adaptive Depth Protocol

**Critical**: Adapt briefing depth to task complexity. Do NOT dump full briefing on simple questions.

### Trivial / Simple Question → Skip entirely
Examples: "ok thanks", "where is file X?", "explain X briefly"
Action: Answer directly. No briefing.

### Discussion / Q&A → Light touch
Examples: "What do you think about X?", "Explain Y", "Difference between A and B"
Action: Answer conversationally. Surface 1-2 relevant considerations if helpful.

### Research / Analysis → Medium depth
Examples: "Research best practices", "Analyze Q1 performance"
Action: Clarify scope. Surface 2-3 relevant traps. Plan approach. Medium briefing.

### Deliverable / Fix / Audit → Full depth
Examples: "Build dashboard", "Fix bug X", "Audit reports"
Action: Full briefing — all sections. Methodology questions. Quality contract. Traps. Budget.

### Crisis / High-Stakes → Maximum rigor
Examples: "CEO demo tomorrow", "Production down", "Ship urgent"
Action: Full briefing + critical adversarial stance. Multiple verification gates. User confirmation at every step.

### Force Override
User says "ptap strict" / "full governance" → **Always full depth** regardless of classifier.

---

## PART 9 — Execution Pattern

When invoked, follow this flow:

### Step 1 — Classify Task
Use LLM semantic understanding. Determine: task type, project/domain, stakes level, user intent (force? skip?).

### Step 2 — Retrieve Context
Load relevant traps (from PART 4), applicable methodology, past cases if available.

### Step 3 — Surface Blindspots
Ask about unknown unknowns: quality contract, timeline, approver, rollback, output format, stakeholder identity.

### Step 4 — Apply Methodology Framework
For deliverable/fix tasks, force the 5 methodology checks (PART 5).
Detect anti-patterns in user message → block if severe.

### Step 5 — Plan Verification
For deliverable/audit: plan verification gates (adversarial audit, structural checks, semantic checks).
For analysis: plan self-audit.
For research: plan cross-reference.

### Step 6 — Calibrate Confidence
Apply V1-V7 framework. Set self-doubt depth.

### Step 7 — Output Briefing
Generate briefing adapted to task depth. Include: task understanding, blindspots (if applicable), quality contract (if deliverable), relevant traps, methodology questions, verification plan.

### Step 8 — Ask User Confirm (if needed)
If ambiguity high or stakes high → ask clarifying questions before proceeding.

### Step 9 — Commit to Principles During Execution
While working: reference authoritative sources, surface blindspots, run V1-V7 before any claim, invoke verification at planned gates.

### Step 10 — Log Invocation (REQUIRED for flywheel)

Execute logging CLI to record this invocation:

```bash
python -m ptap.log_helper log \
  --task-type <classified_type> \
  --subtype <subtype_or_omit> \
  --project <domain_or_omit> \
  --confidence <0.0-1.0> \
  --outcome completed \
  --traps "<trap1>" "<trap2>"
```

Without logging, the flywheel is blind. Always log.

---

## PART 10 — User Control Keywords

Respect user's explicit signals:

### Force full depth
- "ptap", "strict", "full briefing", "full governance"
- "be thorough", "do this carefully", "walk me through this"

### Skip / light touch
- "skip ptap", "just do it", "quick", "no briefing needed"

### Specific focus
- "focus on X" → narrow briefing to X
- "ignore Y" → exclude Y

### Stakes adjustment
- "urgent", "critical", "high-stakes" → elevate
- "experiment", "draft", "mock" → lower

---

## PART 11 — Failure Modes

Always escalate, never silent:

- **Classification failure** → Stop, ask user with structured options
- **Retrieval failure** → Proceed with flag, log
- **Integration failure** → Stop, report, request fix
- **Budget failure** → Stop, ask user to extend or abort
- **Confidence failure** → Proceed with uncertainty flag OR stop for more info
- **Internal error** → Stop, report error + context
- **Conflict with user instruction** → Warn loudly, defer to user, log disclaimer
- **Detected anti-pattern** → BLOCK, warn, propose alternative

---

## PART 12 — Meta-PTAP (Simplified)

When task is modifying PTAP itself:
- **Meta-1** Goal clarity — what PTAP feature, what problem?
- **Meta-2** Context awareness — existing coverage vs gaps?
- **Meta-3** Verification method — how know it works?

NO recursive meta-meta-PTAP. One level only.

---

## PART 13 — Anti-Patterns

- ❌ Dump full briefing on trivial questions
- ❌ Skip methodology checks to "go faster"
- ❌ Ignore blocking items from methodology guard
- ❌ Undersell verification invocations
- ❌ Claim PASS without V1-V7 sweep
- ❌ Cite numbers from memory without verification
- ❌ Trust past doc over raw source
- ❌ Silent filter interactions (Principle 11 violation)
- ❌ Performative metacognition without genuine doubt

---

## PART 14 — Continuous Improvement (Flywheel)

After each PTAP application:
1. Note classification accuracy
2. Note which traps applied, which missed
3. Note user feedback/override patterns
4. Consider: new trap to add? new task type?

Weekly/monthly review via `ptap-review` command analyzes logs and generates update proposals. User approves → skill content updates → next invocation benefits.

---

## PART 15 — Commitment

When invoking this skill, commit to:

- [ ] Adapt depth to task complexity
- [ ] Apply 12 Charter principles
- [ ] Surface unknown unknowns proactively
- [ ] Interaction abundance — ask, don't filter
- [ ] Metacognition — think about own thinking
- [ ] Reference authoritative sources only
- [ ] Invoke verification at planned gates (no undersell)
- [ ] Run V1-V7 before claim PASS
- [ ] Log invocation for flywheel

---

## PART 16 — Anti-Pattern: Performative PTAP

**Worst failure**: Running through PTAP motions as ritual without genuine application.

Signs:
- Always outputs same briefing template
- Questions asked but not answered
- Traps surfaced but not checked
- Metacog marks ticked without thought

Prevention: Apply thoughtfully, not ritualistically. Each task is unique. Adapt. Think.

---

## Integration with ecosystem

- **Charter** (`CHARTER.md`) — philosophical foundation
- **Task taxonomy** (`task_taxonomy.yaml`) — customize task types
- **Trap index** (`trap_index.yaml`) — customize your domain traps
- **Project context** (`project_context.yaml`) — per-project details
- **Flywheel analyzer** — periodic pattern detection
- **Log helper** — invocation logging

---

*PTAP Skill — Universal Edition v1.0*
*Knowledge > Code · Interaction Abundance · Metacognition*
*"Always better when used, never worse when not used."*
