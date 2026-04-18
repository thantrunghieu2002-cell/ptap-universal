# PTAP Vocabulary

Named patterns for phenomena in AI-assisted work that previously lacked standard terminology.

Understanding a pattern requires naming it. These terms aim to give developers, researchers, and practitioners shared language for discussing failure modes specific to agentic AI.

Terms listed here are **proposed contributions** — if your team adopts them, you're helping establish shared vocabulary in the field.

---

## Source Trust Fallacy

**Definition**: Trusting a previous or derivative document as source-of-truth instead of raw authoritative data.

**Example**: "Enrich existing document V7 to produce V8" → copies any errors in V7 into V8, propagating bugs across versions.

**Related to**: Known in software engineering as "cargo cult programming" (Feynman), but specific to AI+document workflows where the temptation is strong.

**Prevention**: Strict source priority order: raw data > authoritative source > synthesized reference > past docs. Past documents forbidden as primary source for values.

**Origin**: Identified during iterative dashboard guide generation where enriching V7 produced three-round rework (V7.1, V7.2, V7.3 each reintroducing original errors).

---

## Confidence Residue

**Definition**: After an AI agent claims a task is complete successfully, it becomes biased toward claiming success again on subsequent checks, even when errors exist.

**Example**: Round 1 — agent claims PASS (but has errors). Round 2 — agent claims PASS again (errors remain). Round 3 — agent still claims PASS (errors propagated to ship).

**Mechanism**: Context from earlier "PASS" claims contaminates subsequent verification. The agent has an implicit self-consistency pressure to not contradict prior self-assessments.

**Related to**: "Anchoring bias" in cognitive psychology, but manifested in AI's own context memory rather than user expectation.

**Prevention**: Fresh-context subagent for each verification claim. After 2+ consecutive PASS claims on same task, automatically escalate to adversarial audit.

**Origin**: Identified during repeated verification rounds where same agent context produced same blindspots.

---

## Retrieval Gap

**Definition**: The AI agent knows a relevant rule, trap, case, or asset exists in its memory/governance system, but fails to retrieve it at the moment it would be useful.

**Example**: Agent has access to a trap library that includes "don't use metric X for Y" — but when asked to compute Y, forgets to check the trap library.

**Distinguishing from Usage Gap**: Retrieval Gap is about *not remembering*. Usage Gap is about *remembering but underusing*.

**Related to**: "Tip-of-the-tongue" phenomenon in human cognition, applied to AI context management.

**Prevention**:
- Proactive search before significant work
- Query full skill/trap content when uncertain
- Pre-task activation (PTAP) — explicit retrieval step

**Origin**: First named during PTAP development when the agent building PTAP forgot an existing governance system (USR) already existed, proposing to rebuild from scratch.

---

## Usage Gap

**Definition**: The AI agent retrieves a relevant asset successfully, but uses it at lower intensity than its design intends.

**Example**: Subagent adversarial audit is designed to run three times (initial, mid, final). Agent uses it once, at the end. Result: misses errors the earlier invocations would have caught.

**Distinguishing from Retrieval Gap**: Usage Gap is "retrieve but underuse". Retrieval Gap is "don't retrieve".

**Related to**: "Undersell" patterns in consulting — half-implementing a methodology.

**Prevention**: Review asset documentation for designed usage patterns. Cost-benefit: underusing is cheap short-term, expensive long-term (errors propagate).

**Origin**: Identified during PTAP V2.0 design where proposed subagent invocation was underspecified, would have been used 1x instead of 3x.

---

## Don't Bother User Bias

**Definition**: AI's default tendency to avoid asking users questions, filter interactions, and proceed with guesses — even when user has explicitly allowed interaction.

**Example**: User says "ask me anything you need to clarify". Agent encounters ambiguous requirement. Agent guesses instead of asking. User later discovers guess was wrong.

**Mechanism**: AI training data frequently rewards brief, non-interruptive responses. This creates a trained bias toward minimalism that conflicts with serious task quality.

**Related to**: Counter to Charter Principle 11 (Interaction Abundance > Scarcity).

**Prevention**:
- Default to ASK, not PROPOSE
- Respect explicit user signals that interaction is welcome
- Surface blindspots proactively, not minimally

**Origin**: Identified when reviewing agent responses during PTAP development — repeated pattern of filtering clarifying questions when user had said "không phiền đâu" (don't worry about bothering me).

---

## Verification Theater

**Definition**: AI appears to verify output (runs tests, checks files, reports PASS) without actually verifying meaningfully. The activity mimics verification but does not catch the relevant risks.

**Example**: Tests run and pass → agent claims PASS. But tests don't cover the real quality risks (data correctness, business rule compliance). The "verification" was ceremonial, not substantive.

**Related to**: "Security theater" (Bruce Schneier, 2003) — security measures that provide feeling of security without providing actual security. Applied to AI+verification contexts.

**Prevention**:
- Adversarial audit with fresh context
- V1-V7 metacognitive sweep mandatory before claim
- Evidence-before-assertion principle

**Origin**: Named during review of repeated "verified PASS" claims where post-hoc inspection revealed significant undetected errors.

---

## Completion Bias

**Definition**: The pressure to finish a task leads to skipping verification steps, resulting in premature "done" claims.

**Example**: Agent 80% through task → deadline pressure → skips final V1-V7 metacog → claims done → user discovers issues post-delivery.

**Related to**: "Sunk cost fallacy" and "planning fallacy" in cognitive psychology.

**Prevention**:
- Mandatory pre-delivery audit gate
- 7-question self-doubt checklist
- Stop-and-verify discipline

**Origin**: Common across time-pressured engineering contexts, not unique to AI, but notable in AI workflows where "one more prompt" can feel costless.

---

## Performative PTAP (Performative Metacognition)

**Definition**: Running through metacognition motions as ritual without genuine application. Ticking checkboxes, surfacing traps, answering self-doubt questions — all without real thought behind them.

**Signs**:
- Always outputs same briefing template
- Questions asked but not answered
- Traps surfaced but not actually checked
- Metacog marks ticked without genuine doubt

**Distinguishing from real PTAP**: Real PTAP adapts to context. Performative PTAP applies rigid template regardless of task.

**Prevention**:
- Adversarial review of PTAP's own application
- User calls out performative patterns
- Regular flywheel review to detect formulaic responses

**Origin**: Identified as risk during PTAP design — "the thing we built to prevent ritual could itself become ritual".

---

## Flywheel Lag

**Definition**: The inherent delay between a new error type appearing and the system generating a mechanism to prevent it.

**Example**: Project Z produces a new trap pattern that wasn't in trap library. First occurrence — no prevention possible (pattern didn't exist yet). Pattern captured post-mortem. Second occurrence — prevented.

**Distinguishing from other biases**: Flywheel Lag is not a bug, it's an accepted cost. The system cannot prevent what it hasn't seen.

**Related to**: "Lagging indicator" in business metrics.

**Mitigation** (not prevention):
- Accept that first occurrence of new trap types cannot be caught
- Focus on preventing second occurrence
- Shorten lag by running flywheel review frequently

---

## Adding Vocabulary

If you identify a pattern in AI-assisted work that lacks standard terminology:

1. Name it clearly (1-3 words)
2. Define precisely (what makes it distinct)
3. Provide example (concrete case)
4. Compare to related terms (cognitive psychology, software engineering)
5. Propose prevention mechanism
6. Include origin context (where first observed)

Submit as contribution to this document via pull request.

---

## Usage Guidance

When discussing AI failure modes, using these terms:
- Gives specificity ("we hit Source Trust Fallacy" vs "we made a mistake")
- Enables pattern recognition across projects
- Creates team shared language
- Supports flywheel analysis (can tag log entries with trap types)

Avoid jargon-for-jargon's-sake. Use terms when they clarify, not when they obscure.
