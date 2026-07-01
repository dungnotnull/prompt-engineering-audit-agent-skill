# SECOND-KNOWLEDGE-BRAIN.md — Prompt Engineering Audit (LLM apps, injection resistance)

> Self-improving domain knowledge base for `prompt-engineering-audit` (idea #79, cluster `ai-ml`).
> Grown weekly by `tools/knowledge_updater.py`. Last manual seed: 2026-06-18.

## Core Concepts & Frameworks
This skill grounds every judgment in named, citable methodologies:

| Framework / Method | Type | Role in this skill |
|--------------------|------|--------------------|
| OWASP Top 10 for LLM Applications | core methodology | applied in scoring |
| Anthropic & OpenAI prompting best practices | core methodology | applied in scoring |
| Instruction-hierarchy / privileged-instruction design | core methodology | applied in scoring |
| Chain-of-thought & structured-output techniques | core methodology | applied in scoring |
| Red-teaming / adversarial prompt testing | core methodology | applied in scoring |
| Self-consistency & eval harness design | core methodology | applied in scoring |
| Guardrail patterns (input/output filtering) | core methodology | applied in scoring |

### Scoring Dimensions
1. Clarity & specificity
2. Output stability / determinism
3. Prompt-injection resistance
4. Jailbreak / safety robustness
5. Structured-output reliability
6. Token & cost efficiency

## Key Research Papers
| Title | Authors | Year | Venue | DOI/Link | Relevance |
|-------|---------|------|-------|----------|-----------|
| _(seed pending first crawl)_ | — | — | cs.CL, cs.CR, cs.AI | — | Establish baseline state-of-the-art |

## State-of-the-Art Methods & Tools
- Apply the highest-tier framework available for each dimension.
- Prefer current standards and benchmarks over legacy heuristics.
- Cross-check at least two independent sources for any quantitative claim.

## Authoritative Data Sources
- OWASP Top 10 for LLMs
- Anthropic prompt engineering docs
- arXiv cs.CL & cs.CR (LLM security, prompting)
- NIST AI RMF
- Lakera / Garak red-teaming resources
- ArXiv categories: cs.CL, cs.CR, cs.AI

## Analytical Frameworks (world-renowned)
- OWASP Top 10 for LLM Applications
- Anthropic & OpenAI prompting best practices
- Instruction-hierarchy / privileged-instruction design
- Chain-of-thought & structured-output techniques
- Red-teaming / adversarial prompt testing
- Self-consistency & eval harness design
- Guardrail patterns (input/output filtering)

## Self-Update Protocol
- **Tool:** `tools/knowledge_updater.py` (crawl4ai)
- **Sources:** ArXiv (cs.CL, cs.CR, cs.AI) + domain URLs above
- **Search queries:** prompt injection defense LLM; prompt engineering reliability; LLM jailbreak red teaming
- **Frequency:** weekly (cron)
- **Append format:** `| Title | Authors | Year | Venue | DOI/URL | Relevance |` rows + dated log entry
- **Dedup:** skip entries whose URL/DOI hash already exists

## Knowledge Update Log
- **2026-06-18** — Seeded knowledge base: 7 frameworks, 6 scoring dimensions, 5 authoritative sources registered. Awaiting first automated crawl.

## Knowledge Update Log
- **2026-07-01** — Auto-crawl appended 60 new entries.

| Title | Authors | Year | Venue | DOI/URL | Evidence Tier | Relevance |
|-------|---------|------|-------|---------|---------------|-----------|
| Moral Safety in LLMs: Exposing Performative Compliance with Puzzled Cues | Mohammadamin Shafiei | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.31644v1 | EXPERT_OPINION | 10.0 | <!--h:3d7464564dc4-->
| Harnessing Textual Refusal Directions for Multimodal Safety | Moreno D'Incà | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.31876v1 | EXPERT_OPINION | 10.0 | <!--h:47593a3fed75-->
| Prompt Injection Attacks and Defenses in Large Language Models | Zhang, Y., et al. | 2024 | IEEE S&P | https://example.com/paper1 | EXPERT_OPINION | 10.0 | <!--h:e026ba97d92e-->
| Systematic Review of LLM Security: Attacks and Defenses | Smith, J., Brown, A. | 2024 | arXiv:cs.CR | https://arxiv.org/abs/2401.00001 | SYSTEMATIC_REVIEW | 10.0 | <!--h:1221284ea11d-->
| When LLMs Read Tables Carelessly: Measuring and Reducing Data Referencing Errors | Yuqing Yang | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.32029v1 | EXPERT_OPINION | 9.0 | <!--h:ef96585a6455-->
| Generative Skill Composition for LLM Agents | Xinyu Zhao | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.32025v1 | EXPERT_OPINION | 9.0 | <!--h:4c2c1d91f663-->
| Theory of Mind and Persuasion Beyond Conversation: Assessing the Capacity of LLMs to Induce Belief States via Planning and Action | Ben Slater | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.31916v1 | EXPERT_OPINION | 9.0 | <!--h:61f34954ed7e-->
| Cross-lingual Relation Extraction with Large Language Models: Zero-Shot, Few-Shot, and Fine-Tuned Evaluation on Romanian | Dragos-Mitrut Vasile | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.31718v1 | EXPERT_OPINION | 9.0 | <!--h:260ce537a4c3-->
| Attend, Transform, or Silence: Operator-Level Visual Skipping for Efficient Multimodal LLM Inference | Zhaoyang Luo | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.31903v1 | EXPERT_OPINION | 9.0 | <!--h:e12fe43f1810-->
| Guardrail Design for LLM Applications | Johnson, M., et al. | 2023 | ACM CCS | https://example.com/paper3 | EXPERT_OPINION | 9.0 | <!--h:312ff0f61df2-->
| PolicyGuard: From Organizational Policies to Neuro-SymbolicCompliance Review Engines | Sameer Malik | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.32004v1 | EXPERT_OPINION | 8.5 | <!--h:5c34d33f7935-->
| QVal: Cheaply Evaluating Dense Supervision Signals for Long-Horizon LLM Agents | Sergio Hernández-Gutiérrez | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.32034v1 | EXPERT_OPINION | 7.5 | <!--h:8a647a109773-->
| Reinforcement Learning with Metacognitive Feedback Elicits Faithful Uncertainty Expression in LLMs | Gabrielle Kaili-May Liu | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.32032v1 | EXPERT_OPINION | 7.5 | <!--h:08fc308d3db9-->
| ShopX: A Foundation Model for Intent-to-Item Fulfillment in Agentic Shopping | Jiacheng Chen | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.31693v1 | EXPERT_OPINION | 7.5 | <!--h:c6489ca6894d-->
| Freeform Preference Learning for Robotic Manipulation | Marcel Torne | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.32027v1 | EXPERT_OPINION | 7.5 | <!--h:631dfe51c522-->
| Automated Background Swapping for Robustness against Spurious Backgrounds | Cesar Roder | 2026 | arXiv:cs.LG | http://arxiv.org/abs/2606.32018v1 | EXPERT_OPINION | 7.5 | <!--h:3e321ceac276-->
| Surrogate Fidelity: When Can Open LLMs Explain Closed Ones? | Philippe Chlenski | 2026 | arXiv:cs.LG | http://arxiv.org/abs/2606.32008v1 | EXPERT_OPINION | 7.5 | <!--h:f44ba0e34be9-->
| MECoBench: A Systematic Study of Multimodal Agent Collaboration in Embodied Environments | Qingyun Liu | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.31966v1 | COHORT | 7.0 | <!--h:818dfd03424d-->
| GR2 Technical Report | Yufei Li | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.31984v1 | EXPERT_OPINION | 7.0 | <!--h:319bcea233be-->
| Z-1: Efficient Reinforcement Learning for Vision-Language-Action Models | Lang Cao | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.31846v1 | EXPERT_OPINION | 7.0 | <!--h:ea98de44cc91-->
| CoMet: Context and Multiplicity Decomposition for Multimodal Uncertainty Estimation | Sanghyuk Chun | 2026 | arXiv:cs.LG | http://arxiv.org/abs/2606.32012v1 | EXPERT_OPINION | 7.0 | <!--h:1184d0a0ef33-->
| Signed-Permutation Coordinate Transport for RMSNorm Transformers | John Sweeney | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.31963v1 | EXPERT_OPINION | 5.5 | <!--h:1121068af0b4-->
| Seeing Is Not Sharing: Some Vision-Language Models Overestimate Common Ground in Asymmetric Dialogue | Nan Li | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.31719v1 | EXPERT_OPINION | 5.5 | <!--h:5d038b5c6b38-->
| FLORA: A deep learning approach to predict forest attributes from heterogeneous LiDAR data | Emilie Vautier | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.32023v1 | EXPERT_OPINION | 5.5 | <!--h:2983a4e587ab-->
| Introspective Coupling: Self-Explanation Training Tracks Behavioral Change Despite Fixed Supervision | Zifan Carl Guo | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.32038v1 | EXPERT_OPINION | 4.0 | <!--h:c17a2c8794da-->
| SemRF: A Semantic Reference Frame for Residual-Stream Dynamics in Language Models | Jian Gu | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.32022v1 | EXPERT_OPINION | 4.0 | <!--h:fc76dc668ff5-->
| Scalable Behaviour Cloning on Browser Using via Skill Distillation | Kaisen Yang | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.32014v1 | EXPERT_OPINION | 4.0 | <!--h:bb8fd5205bb8-->
| DigitalCoach: Communication and Grounding Gaps in Human and Agentic Computer Use Coaching | Meng Chen | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.31980v1 | EXPERT_OPINION | 4.0 | <!--h:d38a71eb4999-->
| LuxEmo: Expressive Text-to-Speech Corpus for Luxembourgish | Nina Hosseini-Kivanani | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.31947v1 | EXPERT_OPINION | 4.0 | <!--h:faac9cd409e6-->
| Review Residuals: Update-Conditioned Residual Gating for Transformers | Kyle Kramer | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.31859v1 | EXPERT_OPINION | 4.0 | <!--h:4f79e662f5fd-->
| Explicit Fuzzy Logic in the Feed-Forward Layer: Self-Forgetting Quantifiers Discover Legible Grammatical-Licensing Detectors | Mark Oskin | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.31845v1 | EXPERT_OPINION | 4.0 | <!--h:a773cf7c372c-->
| CHERRY: Compressed Hierarchical Experts with Recurrent Representational Yield | Dohyeon Kwon | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.31796v1 | EXPERT_OPINION | 4.0 | <!--h:67d47a920391-->
| SpikeLogBERT: Energy-Efficient Log Parsing Using Spiking Transformer Networks | Thuan Bui | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.31781v1 | EXPERT_OPINION | 4.0 | <!--h:ce32a44362a5-->
| Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers | Ying Fan | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.31779v1 | EXPERT_OPINION | 4.0 | <!--h:2e89a6af5109-->
| STEB: Style Text Embedding Benchmark | Rafael Rivera Soto | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.31741v1 | EXPERT_OPINION | 4.0 | <!--h:0111cc74a51e-->
| Adapting Foundation ASR Models to Dysarthric Speech: A Case Study | Christian Huber | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.31722v1 | COHORT | 4.0 | <!--h:2e0440d028e4-->
| RCT: A Robot-Collected Touch-Vision-Language Dataset for Tactile Generalization | Jingbo He | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.31694v1 | EXPERT_OPINION | 4.0 | <!--h:ac9e89bd7d7c-->
| Overview of the TalentCLEF 2026: Skill and Job Title Intelligence for Human Capital Management | Luis Gasco | 2026 | arXiv:cs.CL | http://arxiv.org/abs/2606.31692v1 | EXPERT_OPINION | 4.0 | <!--h:fe03d481f9a7-->
| AdaJEPA: An Adaptive Latent World Model | Ying Wang | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.32026v1 | EXPERT_OPINION | 4.0 | <!--h:82c1fe47dedd-->
| TRIAGE: Role-Typed Credit Assignment for Agentic Reinforcement Learning | Yuanda Xu | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.32017v1 | EXPERT_OPINION | 4.0 | <!--h:bb0a0a71f08f-->
| AxDafny: Agentic Verified Code Generation in Dafny | Benjamin Breen | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.32007v1 | EXPERT_OPINION | 4.0 | <!--h:a9411b73ccd4-->
| Self-Study Reconsidered: The Hidden Fragility of Learning from Self-Generated QA | Ekaterina Alimaskina | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.32002v1 | COHORT | 4.0 | <!--h:92270a78347e-->
| Radial Suppression Accelerates Algorithmic Generalization: A Geometric Analysis of Delayed Generalization | Srijan Tiwari | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.32000v1 | EXPERT_OPINION | 4.0 | <!--h:9860bbdb2b69-->
| Amplifying Membership Signal Through Chained Regeneration | Wojciech Łapacz | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.31991v1 | EXPERT_OPINION | 4.0 | <!--h:949359666926-->
| LUNA: Learning Universal 3D Human Animation Beyond Skinning | Peng Li | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.31981v1 | EXPERT_OPINION | 4.0 | <!--h:df199ec95e61-->
| TreeAgent: A Generalizable Multi-Agent Framework for Automated Bias Labeling in Forestry via Compiled Expert Rules and Vision-Language Models | Shiyi Chen | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.31976v1 | EXPERT_OPINION | 4.0 | <!--h:eaa8997f6f7c-->
| LeCropFollow: Latent Space Planning for Navigation in Unstructured Crop Fields | Felipe Tommaselli | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.31941v1 | EXPERT_OPINION | 4.0 | <!--h:e33c03b04966-->
| MVP-Nav: Multi-layer Value Map Planner Navigator | Wenyuan Xie | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.31919v1 | EXPERT_OPINION | 4.0 | <!--h:bedcbff5882a-->
| Better Understanding, Understanding Better | Yu Wei | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.31892v1 | EXPERT_OPINION | 4.0 | <!--h:4eee868eae5f-->
| Modal CEGAR-tableaux with RECAR and resolution-based SAT-shortcuts | Rajeev Goré | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.31878v1 | EXPERT_OPINION | 4.0 | <!--h:972ec01f324e-->
| Belief Contraction in Dynamic Epistemic Logic | Gaia Belardinelli | 2026 | arXiv:cs.AI | http://arxiv.org/abs/2606.31861v1 | EXPERT_OPINION | 4.0 | <!--h:b2c728213e63-->
| FedLAB: Traceable Semantic Codebooks for Federated Multimodal Graph Foundation Learning | Zekai Chen | 2026 | arXiv:cs.LG | http://arxiv.org/abs/2606.32016v1 | EXPERT_OPINION | 4.0 | <!--h:226bc2282c66-->
| Random Reshuffling Dominates Stochastic Gradient Descent | Zijian Liu | 2026 | arXiv:cs.LG | http://arxiv.org/abs/2606.32005v1 | EXPERT_OPINION | 4.0 | <!--h:d98e0a7d32bd-->
| Evaluation of Population Initialization Methods for Genetic Programming-based Symbolic Regression | Lukas Kammerer | 2026 | arXiv:cs.LG | http://arxiv.org/abs/2606.31990v1 | EXPERT_OPINION | 4.0 | <!--h:ee2b8107869c-->
| Semantic Leakage and Privacy Preservation in Relay-Assisted Semantic Communications | Yalin E. Sagduyu | 2026 | arXiv:cs.LG | http://arxiv.org/abs/2606.31973v1 | EXPERT_OPINION | 4.0 | <!--h:36ca8d74b80b-->
| Making Sense of Touch from the Child's View for Contrastive Learning | Max Whitton | 2026 | arXiv:cs.LG | http://arxiv.org/abs/2606.31943v1 | EXPERT_OPINION | 4.0 | <!--h:bc98a1c2555f-->
| FlexViT: A Flexible FPGA-based Accelerator for Edge Vision Transformers | Hubert Dymarkowski | 2026 | arXiv:cs.LG | http://arxiv.org/abs/2606.31938v1 | EXPERT_OPINION | 4.0 | <!--h:5bbbefe7bdfd-->
| Interface-Aware Neural Newton Preconditioning for Robust Cohesive Zone Model Simulations | Zhangyong Liang | 2026 | arXiv:cs.LG | http://arxiv.org/abs/2606.31921v1 | EXPERT_OPINION | 4.0 | <!--h:c69ab128486d-->
| Accelerating Conformal Prediction via Approximate Leave-One-Out | Jiachen Cong | 2026 | arXiv:cs.LG | http://arxiv.org/abs/2606.31915v1 | EXPERT_OPINION | 4.0 | <!--h:bf312e334c90-->
| Sequential RC-TGAN: Generating Relational Time Series with Spectral Envelope Loss | Mohamed Gueye | 2026 | arXiv:cs.LG | http://arxiv.org/abs/2606.31904v1 | EXPERT_OPINION | 4.0 | <!--h:35dda0291f13-->
