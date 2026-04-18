# Contributing to PTAP

Thank you for considering contributing. PTAP is alpha software and every contribution helps mature it.

## Ways to Contribute

### 1. New Trap Discoveries
Found a failure pattern that isn't in the universal trap library? File a PR to add it.

**Criteria for universal trap**:
- Applies across multiple domains (not only your specific project)
- Has clear symptom and prevention
- Has been observed in real work

**Domain-specific traps**: Keep those in your own `trap_index.yaml`, not universal repo.

### 2. Vocabulary Contributions
Named a pattern that lacked terminology? Propose via PR to `docs/VOCABULARY.md`.

Submission should include:
- Clear name (1-3 words)
- Precise definition
- Concrete example
- Related terms (psychology, SWE, etc.)
- Prevention approach
- Origin context

### 3. Domain Template Examples
Customized PTAP for your domain? Share `examples/` showing how.

Anonymize client-specific details. Focus on transferable patterns.

### 4. Case Studies
Document how PTAP helped (or failed) on a real project. Contribute to `examples/case-studies/`.

Include: situation, application, outcome, lessons. Anonymize as needed.

### 5. Bug Reports and Issues
File GitHub issues for:
- Classifier errors (what task, what classification, what correct)
- Skill content gaps (what scenario isn't covered)
- Tool bugs (analyzer, logger)
- Documentation unclear (which section, what confused)

## Pull Request Process

1. Fork the repository
2. Create a branch: `feature/new-trap`, `docs/vocab-term`, `fix/analyzer-bug`
3. Make your changes
4. Update `CHANGELOG.md` under "Unreleased" section
5. Open PR with:
   - Clear title
   - Description of change
   - Rationale (why this matters)
   - Evidence (example, case)
6. Respond to review feedback

## Quality Guidelines

### For trap contributions
- Name is clear and memorable
- Description is precise (not vague)
- Example is concrete (not abstract)
- Prevention is actionable (not generic)
- Applies_to_tasks list is accurate

### For vocabulary contributions
- Term fills a gap (not duplicate existing term)
- Term is intuitive (evocative of pattern)
- Definition distinguishes from related terms
- Origin context grounds the term

### For code contributions
- Follows existing style in repo
- Has tests or example usage
- No external dependencies unless clearly justified
- Respects the user-gated principle (never auto-apply without user approval)

## Code of Conduct

Be kind. Assume good faith. Discuss ideas, not people. When in doubt, err toward inclusivity.

## What we won't accept

- Fully autonomous "set-and-forget" features (violates user-gated principle)
- Domain-specific content that only applies to one organization
- Vocabulary additions that duplicate existing terms
- Contributions that break backward compatibility without discussion

## Recognition

Contributors are credited in:
- `CHANGELOG.md` for each release they contribute to
- `docs/` where their vocabulary or trap is attributed
- `AUTHORS.md` (if file exists)

## Questions

Open a GitHub issue with the label `question`. Response time may vary — this is alpha software maintained by a small community.

## License

By contributing, you agree your contributions will be licensed under the same MIT License as the project.
