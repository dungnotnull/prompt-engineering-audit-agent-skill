# PROJECT-detail.md — Prompt Engineering Audit (LLM apps, injection resistance)

## Executive Summary
`prompt-engineering-audit` is a Claude Skill in the **AI / ML Systems** cluster (idea #79). It acts as an LLM application security and reliability engineer who audits prompts/system messages for clarity, output stability and prompt-injection resistance. It runs a research-first, evidence-graded harness that profiles the input, selects named world-renowned frameworks, scores the subject across 6 dimensions, challenges its own conclusions, and emits a professional deliverable with a prioritized improvement roadmap.

## Problem Statement
Production LLM prompts are brittle and exploitable. This skill audits prompt systems for clarity, determinism, and resistance to injection/jailbreaks against AI-safety and prompt-engineering best practices.

Domain context: practitioners in ai / ml systems need decisions grounded in citable, current methodology rather than ad-hoc opinion. This skill enforces the evidence hierarchy (Systematic Review > Meta-Analysis > RCT > Cohort > Expert Opinion > Blog) and keeps its knowledge current through a weekly crawl.

## Target Users & Use Cases
- **Trigger example A:** User says *"Evaluate / score / optimize my prompt engineering audit"* → skill runs the full harness and returns a scored report + roadmap.
- **Trigger example B:** User provides an artifact (document, dataset, design, plan) → skill audits it against the frameworks below.
- **Trigger example C:** User asks *"What should I improve first?"* → skill returns the impact/effort-ranked roadmap section only.

## Harness Architecture
```
USER INPUT
   |
   v
[Stage 1] sub-evaluation-framework-selector  --> scoped profile / context
   |
   v
[Stage 2] sub-scoring-engine  --> selected frameworks (OWASP Top 10 for LLM Applications, ...)
   |
   v
[Stage 3] RESEARCH (WebSearch/WebFetch) --> evidence pack  (fallback: SECOND-KNOWLEDGE-BRAIN.md)
   |
   v
[Stage 4] sub-improvement-roadmap  --> 6-dimension score
   |
   v
[Stage 5] sub-quality-reviewer  --> challenge / validation
   |
   v
[Stage 6] MAIN HARNESS --> final deliverable (score table + prioritized roadmap)
```

## Full Sub-Skill Catalog

### sub-evaluation-framework-selector
- **Purpose:** Map the LLM app's risk profile to OWASP-LLM categories and the right audit rubric.
- **Inputs:** scoped context from prior stage + user artifact
- **Outputs:** structured findings passed to the next stage
- **Tools used:** Read, WebSearch, WebFetch, Write
- **Quality gate:** output must be evidence-linked and complete before the harness advances

### sub-scoring-engine
- **Purpose:** Score the prompt system across six dimensions with adversarial test cases.
- **Inputs:** scoped context from prior stage + user artifact
- **Outputs:** structured findings passed to the next stage
- **Tools used:** Read, WebSearch, WebFetch, Write
- **Quality gate:** output must be evidence-linked and complete before the harness advances

### sub-improvement-roadmap
- **Purpose:** Recommend hardening (instruction hierarchy, guardrails, evals) by risk priority.
- **Inputs:** scoped context from prior stage + user artifact
- **Outputs:** structured findings passed to the next stage
- **Tools used:** Read, WebSearch, WebFetch, Write
- **Quality gate:** output must be evidence-linked and complete before the harness advances

### sub-quality-reviewer
- **Purpose:** Run a red-team injection battery and confirm regressions before output.
- **Inputs:** scoped context from prior stage + user artifact
- **Outputs:** structured findings passed to the next stage
- **Tools used:** Read, WebSearch, WebFetch, Write
- **Quality gate:** output must be evidence-linked and complete before the harness advances

## Skill File Format Specification
Frontmatter schema (all skill files):
```yaml
---
name: prompt-engineering-audit            # or sub-<name>
description: <one-line summary shown in /help>
---
```
Required sections in `main.md`: Role & Persona, Workflow (Harness Flow), Sub-skills Available, Tools, Output Format, Quality Gates.

## E2E Execution Flow
1. Parse user request and artifact; if ambiguous, ask targeted intake questions.
2. Run `sub-evaluation-framework-selector` to build the scoped profile.
3. Run `sub-scoring-engine` to lock frameworks: OWASP Top 10 for LLM Applications, Anthropic & OpenAI prompting best practices, Instruction-hierarchy / privileged-instruction design, Chain-of-thought & structured-output techniques....
4. Research: issue WebSearch queries (prompt injection defense LLM; prompt engineering reliability; LLM jailbreak red teaming); WebFetch top authoritative hits; grade evidence. On failure, fall back to SECOND-KNOWLEDGE-BRAIN.md and label the degradation.
5. Run `sub-improvement-roadmap` to score the 6 dimensions.
6. Run `sub-quality-reviewer` challenge pass.


8. Synthesize the final deliverable.

## Scoring Dimensions
1. Clarity & specificity
2. Output stability / determinism
3. Prompt-injection resistance
4. Jailbreak / safety robustness
5. Structured-output reliability
6. Token & cost efficiency

Each dimension is scored 0–5 with an evidence citation and a one-line justification; the overall score is the weighted mean (weights set by `sub-scoring-engine`).

## SECOND-KNOWLEDGE-BRAIN Integration
- **Sources:** ArXiv (cs.CL, cs.CR, cs.AI); OWASP Top 10 for LLMs, Anthropic prompt engineering docs, arXiv cs.CL & cs.CR (LLM security, prompting), NIST AI RMF, Lakera / Garak red-teaming resources.
- **Crawl config:** weekly cron via `tools/knowledge_updater.py` (crawl4ai).
- **Append format:** scored entries (title, authors, year, DOI/URL, key finding, relevance) added to the Knowledge Update Log with a date stamp and dedup by URL/DOI hash.

## Supporting Tools Spec
`tools/knowledge_updater.py`:
- **Inputs:** search queries (above), ArXiv categories, last-run timestamp.
- **Outputs:** appended entries in `SECOND-KNOWLEDGE-BRAIN.md`.
- **Schedule:** weekly.

## Quality Gates (must all be TRUE before final output)
- Every dimension scored with a cited source or explicit fallback label.
- At least one framework from the catalog explicitly applied.
- Challenge phase documented (≥3 counter-arguments considered).


- Roadmap items carry impact + effort ratings.

## Test Scenarios (summary; full set in tests/)
1. Happy-path full audit of a typical ai / ml systems artifact.
2. Ambiguous/incomplete input → intake clarification path.
3. Offline/degraded mode → graceful fallback to knowledge brain.
4. Edge artifact stress test (adversarial input).
5. Roadmap-only request → returns prioritized recommendations.

## Key Design Decisions
1. Framework-grounded scoring only — no ad-hoc criteria.
2. Research-first with explicit graceful degradation.
3. Mandatory challenge phase before synthesis.
4. Impact/effort roadmap is always the final artifact.
5. Self-improving knowledge base via weekly crawl.
