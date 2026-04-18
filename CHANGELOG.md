# Changelog

All notable changes to PTAP will be documented here.

Format based on [Keep a Changelog](https://keepachangelog.com/).

## [1.0.0] - 2026-04-18

### Initial Alpha Release

First public release of PTAP — Pre-Task Activation Protocol.

### Added
- 12 Charter principles (philosophical foundation)
- Universal LLM-native skill (`skills/ptap/SKILL.md`)
- `/ptap` slash command for explicit invocation
- `/ptap-review` slash command for weekly/monthly flywheel review
- `ptap_log_helper.py` for invocation + feedback logging
- `ptap_flywheel_analyzer.py` for pattern detection + proposal generation
- Three customization templates:
  - `trap_index_template.yaml`
  - `task_taxonomy_template.yaml`
  - `project_context_template.yaml`
- Six vocabulary contributions:
  - Source Trust Fallacy
  - Confidence Residue
  - Retrieval Gap
  - Usage Gap
  - Don't Bother User Bias
  - Verification Theater
- Adaptive Depth Protocol (14 task types, scaled briefing depth)
- Metacognitive V1-V7 framework
- Self-Doubt 7 Questions discipline
- User-gated authority hierarchy (Charter Decision 8)
- Semi-auto flywheel (Level 2 learning loop)
- Three-path invocation architecture (skill + slash + keyword)

### Known Limitations
- Alpha status — expect rough edges
- LLM-native classifier ~95-98% accurate (not perfect)
- Requires discipline to run weekly flywheel review
- Token cost for skill invocation (~5-8K per use)
- Not a replacement for domain expertise

### Design Philosophy
- Knowledge > Code
- Interaction Abundance > Scarcity
- Metacognition as Core Discipline

### Migration Notes
This is a clean room / universal version stripped of original deployment
specifics. If adopting: customize templates to your domain before use.

---

## Future Versions (Roadmap)

### [1.1.0] - Planned
- Classifier refinements based on community feedback
- Expanded universal trap library from contributions

### [1.2.0] - Planned
- Additional customization templates (domain-specific examples)
- Enhanced flywheel proposal generation

### [2.0.0] - Future
- Level 3 flywheel (toward more automatic learning)
- Ports to non-Claude-Code platforms

---

## Contributing

See `CONTRIBUTING.md`. New trap discoveries, vocabulary additions, and domain
template examples are especially welcome.
