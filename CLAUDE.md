# CLAUDE.md — Prompt Engineering Audit (LLM apps, injection resistance)

**Skill name:** `prompt-engineering-audit`
**Tagline:** Prompt Engineering Audit (LLM apps, injection resistance)
**Source idea:** #79  |  **Cluster:** `ai-ml` (AI / ML Systems)
**Current phase:** Phase 2 complete (core sub-skills + harness + quality gates). Phase 3 knowledge pipeline scaffolded.

## Problem This Skill Solves
Production LLM prompts are brittle and exploitable. This skill audits prompt systems for clarity, determinism, and resistance to injection/jailbreaks against AI-safety and prompt-engineering best practices.

## Harness Flow Summary
1. **Intake / scoping** → `sub-evaluation-framework-selector.md` gathers context and constraints.
2. **Framework selection** → `sub-scoring-engine.md` chooses the named evaluation frameworks for this case.
3. **Research / evidence** → WebSearch + WebFetch pull authoritative sources; fall back to SECOND-KNOWLEDGE-BRAIN.md if offline.
4. **Scoring / analysis** → `sub-improvement-roadmap.md` scores across the 6 dimensions.
5. **Challenge phase** → devil's-advocate review (`sub-quality-reviewer.md`).
6. **Synthesis** → main harness assembles the final professional deliverable (score + prioritized roadmap).

Standard quality gates apply (see Quality Gates below).

## Sub-skills
- `skills/sub-evaluation-framework-selector.md` — Map the LLM app's risk profile to OWASP-LLM categories and the right audit rubric.
- `skills/sub-scoring-engine.md` — Score the prompt system across six dimensions with adversarial test cases.
- `skills/sub-improvement-roadmap.md` — Recommend hardening (instruction hierarchy, guardrails, evals) by risk priority.
- `skills/sub-quality-reviewer.md` — Run a red-team injection battery and confirm regressions before output.

## Tools Required
- WebSearch, WebFetch (research-first evidence gathering)
- Read, Write (deliverable assembly)
- Bash / Python (run `tools/knowledge_updater.py`)

## Knowledge Sources
- ArXiv categories: cs.CL, cs.CR, cs.AI
- Domain sources: OWASP Top 10 for LLMs, Anthropic prompt engineering docs, arXiv cs.CL & cs.CR (LLM security, prompting), NIST AI RMF, Lakera / Garak red-teaming resources

## Supporting Python Tools
- `tools/knowledge_updater.py` — crawl4ai pipeline that refreshes `SECOND-KNOWLEDGE-BRAIN.md` weekly.

## Active Development Tasks
- [x] Scaffold folder + 8 required deliverables
- [x] Define 7 named evaluation frameworks
- [x] Implement 4 sub-skills (min 3)
- [ ] Wire shared cluster sub-skills across `ai-ml`
- [ ] First live crawl to seed SECOND-KNOWLEDGE-BRAIN knowledge log

## Reference Docs
- `PROJECT-detail.md` — full technical spec
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — phase roadmap
- `SECOND-KNOWLEDGE-BRAIN.md` — self-improving knowledge base
