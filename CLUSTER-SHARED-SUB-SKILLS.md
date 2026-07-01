# CLUSTER-SHARED-SUB-SKILLS.md — AI/ML Cluster Shared Infrastructure

**Purpose:** Define shared sub-skills and standards across the `ai-ml` cluster to prevent duplication and ensure consistency.

**Cluster Members:**
- `prompt-engineering-audit` (idea #79)
- Other AI/ML skills (to be added)

## Shared Sub-Skills

### 1. Evaluation Framework Selector
**Shared ID:** `cluster-ai-ml-evaluation-framework-selector`

**Purpose:** Map the AI/ML application's risk profile to appropriate evaluation frameworks and categories.

**Used by:**
- `prompt-engineering-audit` (as `sub-evaluation-framework-selector`)
- Other cluster skills that need framework selection

**Standard Output:**
```markdown
## Selected Frameworks
- Framework 1: [Name] - [Rationale]
- Framework 2: [Name] - [Rationale]

## Risk Categories
- Category: [Level] - [Justification]
```

### 2. Research & Evidence Gathering
**Shared ID:** `cluster-ai-ml-research-gathering`

**Purpose:** Perform research-first evidence gathering with WebSearch/WebFetch and graceful degradation to cached knowledge.

**Used by:**
- All cluster skills that require external research

**Standard Output:**
```markdown
## Research Findings
- Source 1: [Citation] - [Evidence Tier] - [Key Finding]
- Source 2: [Citation] - [Evidence Tier] - [Key Finding]

## Evidence Hierarchy
- Systematic Review: N sources
- Meta-Analysis: N sources
- RCT: N sources
- Cohort: N sources
- Expert Opinion: N sources
- Blog: N sources
```

### 3. Quality & Challenge Review
**Shared ID:** `cluster-ai-ml-quality-review`

**Purpose:** Run devil's-advocate review and validate findings before output generation.

**Used by:**
- All cluster skills that produce analytical output

**Standard Output:**
```markdown
## Challenge / Devil's-Advocate Notes

### Counter-arguments considered:
1. [Counter-argument 1]
2. [Counter-argument 2]
3. [Counter-argument 3]

### Verdict revisions:
- [Original -> Revised with rationale]
```

## Standardized Output Formats

### Roadmap Output
All cluster skills must use the following roadmap format:

```markdown
## Prioritized Improvement Roadmap

| Priority | Recommendation | Impact (H/M/L) | Effort (H/M/L) | Framework basis |
|----------|----------------|----------------|----------------|-----------------|
| 1 | [Action item] | [Impact] | [Effort] | [Framework] |
| 2 | [Action item] | [Impact] | [Effort] | [Framework] |
| 3 | [Action item] | [Impact] | [Effort] | [Framework] |

**Recommended immediate actions:** [Summary]
```

### Scoring Table Format
All cluster skills must use the following scoring table format:

```markdown
## Scoring Table

| Dimension | Score (0-5) | Evidence / Framework | Justification |
|-----------|-------------|----------------------|---------------|
| [Dimension 1] | [Score] | [Framework] | [Justification] |
| [Dimension 2] | [Score] | [Framework] | [Justification] |
```

## Integration Guidelines

### Adding a New Cluster Member
1. Check shared sub-skills before implementing new ones
2. Use shared output formats for consistency
3. Update this document with new shared components
4. Reference shared sub-skills in your skill's main.md

### Sub-Skill Reuse
- Reference shared sub-skills by their shared ID
- Implement cluster-standard input/output formats
- Contribute improvements back to shared sub-skills

## Evidence Grading Standards

All cluster skills must use the following evidence hierarchy:

1. **Systematic Review** (Tier 5) - Highest quality evidence
2. **Meta-Analysis** (Tier 4) - Statistical synthesis of studies
3. **RCT** (Tier 3) - Randomized controlled trials
4. **Cohort** (Tier 2) - Observational studies
5. **Expert Opinion** (Tier 1) - Professional consensus
6. **Blog** (Tier 0) - Lowest quality, requires verification

## Quality Gates

All cluster skills must implement these quality gates:

1. Every claim must have a cited source or explicit fallback label
2. At least one framework from the shared catalog must be applied
3. Challenge phase must document ≥3 counter-arguments
4. Roadmap items must carry impact + effort ratings
5. Graceful degradation must be labeled when research tools unavailable

## Knowledge Base Standards

All cluster skills should maintain a SECOND-KNOWLEDGE-BRAIN.md with:

- Weekly automated updates via crawl4ai
- Deduplication by URL/DOI hash
- Evidence tier grading
- Relevance scoring (0-10)
- Knowledge Update Log with timestamps

## Version History

- 2026-07-01: Initial cluster shared infrastructure defined for `prompt-engineering-audit`
