# Getting Started with PTAP

15-minute setup for Claude Code users. Adapt as needed for other platforms.

---

## Prerequisites

- Claude Code installed
- A working project directory with `.claude/` structure
- Python 3.9+ (for tool utilities)
- Basic familiarity with your AI agent workflow

---

## Step 1: Install the skill (2 min)

Clone PTAP into your project:

```bash
# From your project root
git clone https://github.com/thantrunghieu2002-cell/ptap-universal .ptap-universal

# Copy skill into Claude Code structure
mkdir -p .claude/skills/ptap
cp .ptap-universal/skills/ptap/SKILL.md .claude/skills/ptap/

# Copy slash commands
mkdir -p .claude/commands
cp .ptap-universal/commands/ptap.md .claude/commands/
cp .ptap-universal/commands/ptap-review.md .claude/commands/

# Copy tools
mkdir -p _shared/tools/ptap
cp -r .ptap-universal/tools/* _shared/tools/ptap/
```

---

## Step 2: Customize your domain (10 min)

PTAP ships with universal skeleton. You provide the domain-specific content.

### Copy templates

```bash
mkdir -p _shared/tools/ptap/ptap_registry

cp .ptap-universal/templates/trap_index_template.yaml \
   _shared/tools/ptap/ptap_registry/trap_index.yaml

cp .ptap-universal/templates/task_taxonomy_template.yaml \
   _shared/tools/ptap/ptap_registry/task_taxonomy.yaml

cp .ptap-universal/templates/project_context_template.yaml \
   _shared/tools/ptap/ptap_registry/project_context.yaml
```

### Customize trap_index.yaml

Open and add your domain-specific traps to the `domain_specific_traps:` section.

Example: If you're a data analytics team:
```yaml
domain_specific_traps:

  - id: DOMAIN-001
    name: "Dashboard filter CSS-only"
    severity: HIGH
    description: "Filter button toggles visual state but doesn't actually filter data"
    example: "Click filter → UI highlights but charts don't change"
    prevention:
      - "Click-test each filter, verify data changes"
    applies_to_tasks: [deliverable_build]

  - id: DOMAIN-002
    name: "Hardcoded business rules in code"
    severity: HIGH
    description: "Business logic embedded in code instead of semantic layer"
    prevention:
      - "All metrics defined in metrics.yml (dbt or equivalent)"
      - "Code references semantic layer"
    applies_to_tasks: [deliverable_build, deliverable_fix]
```

### Customize task_taxonomy.yaml

Add keywords specific to your team's language. Example:

```yaml
strong_deliverable: [build, create, ship, deploy, release, làm, tạo]
strong_fix: [fix, patch, bug, debug, sửa]
# ... your team's vocabulary
```

### Customize project_context.yaml

For each active project, add an entry with stakeholders, known traps, semantic layer paths.

---

## Step 3: First use (3 min)

### Method 1: Slash command

In Claude Code:
```
/ptap build dashboard for client X
```

Expected: PTAP briefing appears with relevant traps, methodology questions, verification plan.

### Method 2: Keyword in message

Type in chat: `"ptap, build dashboard for client X"` or `"làm kỹ: build dashboard..."`

Expected: Agent applies PTAP skill, responds with briefing + clarifying questions.

### Method 3: Agent auto-invokes

Just describe your task naturally. For deliverable tasks, the agent should detect and invoke PTAP skill itself.

---

## Step 4: First flywheel review (after a week)

After using PTAP for ~5-10 tasks:

```
/ptap-review --since 7d
```

Expected output:
- Report on task distribution
- Classification confidence
- Trap hit frequency
- Auto-generated proposals for improvements

Review proposals:
- Approve good ones → you edit trap_index.yaml or task_taxonomy.yaml
- Reject irrelevant ones
- Over time, PTAP becomes sharper for your domain

---

## Troubleshooting

### Skill doesn't fire

**Check**: Skill file exists at `.claude/skills/ptap/SKILL.md`

**Try**: Type "ptap" explicitly in your message, or use slash command `/ptap`

### Briefing is too long

Skill has **Adaptive Depth Protocol** (PART 8). If briefing is wrong depth:
- Simple task getting full briefing? Check classifier heuristics in `task_taxonomy.yaml`
- Complex task getting brief? Invoke with force keyword: "ptap strict" or `/ptap`

### Classifier keeps misclassifying

Expected — PTAP alpha has ~95% accuracy, not 100%.

**Mitigation**:
- Add domain keywords to `task_taxonomy.yaml`
- Run `/ptap-review` weekly to detect weaknesses, apply proposals
- Use force keywords when needed

### Tools not found (Python module not installed)

```bash
# From your project root
cd _shared/tools/ptap
python -c "from ptap_log_helper import log_invocation; print('OK')"
```

If that fails, check Python path:
```bash
python -m ptap_log_helper log --help
```

---

## What's next?

- Read `CHARTER.md` for deep philosophy
- Read `docs/ARCHITECTURE.md` for 7-layer details
- Read `docs/VOCABULARY.md` for named patterns
- Start logging real usage, run `/ptap-review` weekly, iterate

---

## Honest expectations

PTAP is not magic. It is:
- A **framework** for structured AI agent collaboration
- **Alpha software** — expect rough edges
- **Adaptive** — gets better as you feed it domain context
- **User-gated** — requires your engagement to improve

If you invest the 10 minutes of customization + weekly 5 minutes of review, PTAP compounds in value. If you install and forget, you'll get moderate improvement but miss the learning loop.

The choice is yours.

---

## Getting help

- Read `docs/` for deep dives
- Read `examples/` for concrete illustrations
- File issues on the GitHub repo
- Contribute improvements back (see `CONTRIBUTING.md`)
