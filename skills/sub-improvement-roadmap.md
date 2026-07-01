---
name: sub-improvement-roadmap
description: (prompt-engineering-audit) Recommend hardening (instruction hierarchy, guardrails, evals) by risk priority.
---

# Sub-skill: improvement-roadmap

## Purpose
Recommend hardening (instruction hierarchy, guardrails, evals) by risk priority.

## When the Harness Calls This
Stage matching `sub-improvement-roadmap` in the `prompt-engineering-audit` main workflow.

## Inputs
- The user's artifact and any scoped context from prior stages.
- Relevant frameworks: OWASP Top 10 for LLM Applications, Anthropic & OpenAI prompting best practices, Instruction-hierarchy / privileged-instruction design, Chain-of-thought & structured-output techniques....

## Procedure
1. Read the incoming context and the artifact.
2. Apply the relevant framework(s) for this stage.
3. Use WebSearch/WebFetch to verify any factual claim; grade evidence by tier.
4. Produce structured output for the next stage.

## Outputs
- Structured findings (markdown) passed to the next harness stage.
- Explicit citations or a labeled fallback to `SECOND-KNOWLEDGE-BRAIN.md`.

## Quality Gate
- Output is complete, evidence-linked, and within scope.
- No unsupported claims; ready for the next stage.
