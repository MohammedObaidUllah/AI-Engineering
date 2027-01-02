# 180-day AI Engineering syllabus

December 28, 2026 – June 25, 2027. Revised applied AI engineering curriculum; not an exhaustive audit of the original external checklist. Days 1–6 completed; remaining topics planned, not mastered.

For each day: explain concepts, implement independently, test edge cases, record evidence and interview feedback in the daily log. Review after 1, 7 and 30 days; audit gaps every seventh day and remediate before dependent topics. Practice DSA and communication daily; start job applications before completion. Keep the dates as targets, not proof of mastery.

## Execution rules — locked baseline (Dec 30, 2026)

- Check off a day only after the scheduled lesson or recovery session is completed; this is not proof of mastery. Record topic-level proficiency and evidence in the daily log:
  - **L0 — Pending:** not studied.
  - **L1 — Foundation:** explain the concept and demonstrate a small example.
  - **L2 — Application:** implement independently, test and debug.
  - **L3 — Production:** demonstrate reliability, security, performance and trade-offs with measured evidence.
- Target L2 for Python, Git, SQL, APIs, FastAPI, testing, LLM integration, RAG, tool calling, evaluations and deployment. Target L1–L2 for math, ML, PyTorch, transformers and fine-tuning. Start at L1 for distributed inference, Kubernetes and advanced research/optimization. No claim of mastery just because the calendar advances. Use only public/synthetic data for V1; defer full user authentication, ORM/migrations and advanced database concurrency to later implementation days.
- Normal days: approximately six focused technical hours if available; theory, exercises, project work, DSA, mock interview and documentation. Recovery days (every seventh day, 25 total): lighter, roughly 2–3 focused hours or rest if caught up; no new heavy modules. Review 1/7/30-day topics and audit gaps. Project milestones on recovery days are review/release gates for work done earlier, not new builds.
- If behind, reduce optional depth, not fundamental prerequisites, tests, security or evaluations; record deferred items and redistribute during weekly audit. If prerequisites remain weak, postpone dependent tasks or milestone rather than double the workload. Revise the syllabus only during weekly audits based on evidence; maintain dates as targets.
- Keep DSA practice (including DP, graphs and other patterns) and concise technical communication ongoing on normal days. Weekly evidence: independent exercise, tests, architecture/design note, evaluation table or failure postmortem as appropriate. Use public/synthetic realistic data, not confidential data.
- GitHub: learners write, test, commit and push their own code; retain daily logs. Start résumé and portfolio preparation early; apply to suitable roles from February onward, not after Day 180.

### Living AI project and career milestones

| Target | Deliverable |
|---|---|
| Day 014 (Jan 10) | Initial technical résumé |
| Day 028 (Jan 24) | GitHub portfolio review and V1 progress check |
| Day 035 (Jan 31) | V1 — minimal Documentation Assistant prototype; reproducible deployment/demo |
| Day 055 (Feb 20) | End-to-end ML project with baseline and evaluation |
| Day 070 (Mar 7) | Deep-learning mini-project review |
| Day 084 (Mar 21) | V2 — improved LLM app and measured comparison with V1 |
| Day 105 (Apr 11) | V3 — Intelligent Documentation Assistant, production RAG |
| Day 126 (May 2) | AI GitHub Engineering Agent |
| Day 180 (Jun 25) | AI Customer Support and Operations Platform; final assessment |

**V1 (Days 24–35):** Keep the stack small: Python, FastAPI, Pydantic, PostgreSQL, simple keyword retrieval, one allowlisted read-only Python tool, pytest, JSON evaluation script, Docker and an LLM API (Gemini if a free tier is available). Use a provider adapter or mock for reproducible tests. No LangChain or vector DB required for V1. Ship a documented public-data ingestion/retrieval flow, grounded answers with source IDs/citations and abstention, simple tool validation, and tested failure responses. Include a small labeled evaluation set (e.g. 15–20 cases), report actual citation/answer results and latency, and publish a README with run commands, architecture, limitations, and demo. No secrets in Git. Deploy live only if available at acceptable cost without compromising project time; Docker/local run plus a recorded demonstration is acceptable. January release is a target, not a guarantee of hiring.

**V2 (Days 36–84):** Use mathematics, ML/DL and LLM lessons to improve the same prototype rather than create dozens of disconnected repos. Demonstrate a simple model/retrieval or provider comparison, validated structured outputs, error handling and a measured before/after evaluation. Keep separate small ML and DL learning artifacts.

**V3 (Days 85–105):** Upgrade the prototype with production-grade retrieval experiments: embeddings, BM25 + vector hybrid search, reranking, citations, abstention, metadata and retrieval-time ACL filtering. Explicitly implement and test deduplication, incremental indexing, updates/deletes, freshness/versioning, schema drift, idempotent ingestion, lineage and reconciliation on realistic messy public/synthetic documents; include unauthorized documents, conflicting sources, outdated sources and injected failures. Measure retrieval/grounding accuracy, latency and cost versus earlier releases. No real confidential data.

**Agent and capstone:** Build agents in plain Python before frameworks; only then recreate the state machine in LangGraph and integrate MCP. Use allowlisted, least-privilege tools, bounded loops, approvals for side effects, error recovery and audit logs. Reuse the tested components in the final support/operations platform. Each major portfolio release requires tests, evaluation evidence, architecture explanation, reproducible run instructions, a demo and known limitations.

**Daily log format:** Day/date/status; topic and L0–L3 assessment; practical implementation and tests; mistakes and pending gaps; assessment feedback; 1/7/30-day revision targets; commit evidence when available. A checkbox is completion, not competence.

## Software engineering

- [x] Day 001 (2026-12-28): AI engineering and Python foundations
- [x] Day 002 (2026-12-29): Collections, complexity, Text Analyzer
- [x] Day 003 (2026-12-30): Tuples, mutability, identity, shallow/deep copy, comprehensions; verify Day 2 understanding
  - L2 (provisional): tuples, comprehensions, frequency counting, Grade Analyzer and assertion testing.
  - L1 (provisional): shallow/deep copy explanations, hash collisions, auxiliary space analysis and Group Anagrams (guided).
  - Evidence: [Day 003 learning log](learning-logs/day-003.md); Grade Analyzer and both anagram exercises. Reassess revision gaps before raising proficiency.
- [x] Day 004 (2026-12-31): Functions, scope, closures, arguments, decorators and recursion (small examples)
  - L2 (provisional): functions, argument handling, closures, decorators and recursive implementations.
  - L1 (provisional): recursive complexity analysis; revise exact call counts and asymptotic bounds.
  - Evidence: [Day 004 learning log](learning-logs/day-004.md); recursive sum and Fibonacci exercises, edge-case testing and six-question mock interview.
- [x] Day 005 (2027-01-01): Iterators, generators, functional programming; independent exercises
  - L2 (provisional): functional programming, generator implementation, Two Sum and complexity.
  - L1 (provisional): iterator protocol and exhaustion; revise precise definitions.
  - Evidence: [Day 005 learning log](learning-logs/day-005.md); independent exercises, three reported passing Two Sum tests and five-question mock interview.
- [x] Day 006 (2027-01-02): Exceptions, files, JSON, CSV, pathlib; add persistence to a small CLI
  - L2 (provisional, guided): JSON persistence, file modes and path handling; implemented and tested in the Study Session Tracker.
  - L1 (provisional): exception handling and CSV; revisit raising exceptions, json.dump argument order and enumerate.
  - Evidence: [Day 006 learning log](learning-logs/day-006.md); successful restart, 90-minute total, invalid JSON safe exit and recovery; four-question knowledge check.
- [ ] Day 007 (2027-01-03): RECOVERY — assess Python, review Git fetch/pull/merge/rebase with a sandbox history, resolve pending gaps
- [ ] Day 008 (2027-01-04): Classes, objects, constructors, encapsulation
- [ ] Day 009 (2027-01-05): Inheritance, composition, polymorphism, abstraction
- [ ] Day 010 (2027-01-06): Dataclasses, type hints, protocols, generics (foundation)
- [ ] Day 011 (2027-01-07): SOLID and practical design patterns; refactor small code
- [ ] Day 012 (2027-01-08): Modules, packages, venv/uv, dependencies, lockfiles; Git branches, merge conflicts, restore/revert, PR workflow
- [ ] Day 013 (2027-01-09): pytest, fixtures, mocks, debugging; unit tests on existing CLI
- [ ] Day 014 (2027-01-10): RECOVERY — refactoring and Python assessment; prepare initial technical résumé by Jan 10
- [ ] Day 015 (2027-01-11): Arrays, hashing, two pointers, sliding windows
- [ ] Day 016 (2027-01-12): Stacks, queues, linked lists
- [ ] Day 017 (2027-01-13): Sorting, binary search, recursion
- [ ] Day 018 (2027-01-14): Trees, heaps, priority queues
- [ ] Day 019 (2027-01-15): Graphs, BFS, DFS
- [ ] Day 020 (2027-01-16): Greedy, backtracking and introductory dynamic programming; continue as spaced DSA practice
- [ ] Day 021 (2027-01-17): RECOVERY — DSA assessment, revisit weak patterns
- [ ] Day 022 (2027-01-18): Linux, shell, permissions, processes; environment variables and secrets
- [ ] Day 023 (2027-01-19): Networking, DNS, TCP/IP, TLS, HTTP; request/response and timeouts
- [ ] Day 024 (2027-01-20): V1 kickoff: REST, HTTP client, status codes, contracts; minimal LLM API call, project scope and public source dataset
- [ ] Day 025 (2027-01-21): V1 FastAPI: routes, Pydantic request/response schemas, simple endpoint and API tests
- [ ] Day 026 (2027-01-22): V1 FastAPI: dependency injection, middleware, errors, request timeouts, input validation, authentication vs authorization, and basic API security
- [ ] Day 027 (2027-01-23): V1 SQL: CRUD, joins, grouping, subqueries; PostgreSQL setup and simple document schema
- [ ] Day 028 (2027-01-24): RECOVERY — backend/V1 review, debug current work, GitHub portfolio review (Jan 24)
- [ ] Day 029 (2027-01-25): V1 data persistence: PostgreSQL schemas, keys, constraints, normalization, parameterized queries; basic CRUD, transaction and index concepts
- [ ] Day 030 (2027-01-26): V1 ingestion and retrieval: public Markdown/text, document IDs, simple keyword ranking, source metadata and citations
- [ ] Day 031 (2027-01-27): V1 grounded answers: LLM API + retrieved context, prompt template, abstention, structured output, bounded retries
- [ ] Day 032 (2027-01-28): V1 read-only tool calling: explicit Python function allowlist, validate inputs/outputs; simple tool tests
- [ ] Day 033 (2027-01-29): V1 evaluation and reliability: pytest, small JSON golden set for retrieval/citations/abstention/tool failures; measure results, no secret leakage
- [ ] Day 034 (2027-01-30): V1 release preparation: Docker/Compose, local end-to-end demo; free deployment only if practical, README, architecture and reproducible instructions
- [ ] Day 035 (2027-01-31): RECOVERY / MILESTONE — verify already-built V1 with tests and demo, address gaps, publish tagged release when criteria pass; no new heavy topic

## Math and machine learning

- [ ] Day 036 (2027-02-01): Vectors, matrices, tensors
- [ ] Day 037 (2027-02-02): Dot products, norms, similarity, matrix multiplication
- [ ] Day 038 (2027-02-03): Linear transformations, eigenvalues, SVD, PCA (intuition + small numerical example)
- [ ] Day 039 (2027-02-04): Derivatives, partial derivatives, chain rule
- [ ] Day 040 (2027-02-05): Gradients and optimization; implement a simple gradient descent example
- [ ] Day 041 (2027-02-06): Probability, conditional probability, Bayes; introductory distributions, expectation and variance
- [ ] Day 042 (2027-02-07): RECOVERY — math practice and gap audit
- [ ] Day 043 (2027-02-08): NumPy, broadcasting, vectorization, random seeds
- [ ] Day 044 (2027-02-09): Pandas, joins, missing data, EDA; schema validation and data cleaning
- [ ] Day 045 (2027-02-10): Statistics: distributions, expectation/variance, sampling, visualization and hypothesis testing
- [ ] Day 046 (2027-02-11): ML workflow, splitting, leakage, preprocessing, class imbalance and baselines
- [ ] Day 047 (2027-02-12): Linear regression, losses, regularization
- [ ] Day 048 (2027-02-13): Logistic regression and classification; confusion matrix and baseline
- [ ] Day 049 (2027-02-14): RECOVERY — data and ML assessment
- [ ] Day 050 (2027-02-15): KNN, Naive Bayes, SVM (foundation and comparison lab)
- [ ] Day 051 (2027-02-16): Decision trees, random forests, gradient boosting
- [ ] Day 052 (2027-02-17): Clustering, K-means, DBSCAN, dimensionality reduction
- [ ] Day 053 (2027-02-18): Accuracy, precision, recall, F1, ROC-AUC, calibration; error analysis and fairness
- [ ] Day 054 (2027-02-19): Feature engineering, scikit-learn pipelines, cross-validation, bias-variance, tuning (small experiment)
- [ ] Day 055 (2027-02-20): End-to-end ML mini-project: reproducible baseline, comparison, experiment tracking and short evaluation report (build on prior labs)
- [ ] Day 056 (2027-02-21): RECOVERY — math/ML cumulative assessment and remediation

## Deep learning

- [ ] Day 057 (2027-02-22): Perceptrons, networks, activations, initialization
- [ ] Day 058 (2027-02-23): Forward pass and losses; numerical examples
- [ ] Day 059 (2027-02-24): Backpropagation, computational graphs
- [ ] Day 060 (2027-02-25): SGD, momentum, Adam, schedules; gradient stability
- [ ] Day 061 (2027-02-26): PyTorch, autograd, devices
- [ ] Day 062 (2027-02-27): Datasets, DataLoaders, training loops; dropout, normalization, checkpoints (continue in project)
- [ ] Day 063 (2027-02-28): RECOVERY — train/debug a small network, assess foundations
- [ ] Day 064 (2027-03-01): CNNs and vision; transfer learning introduction
- [ ] Day 065 (2027-03-02): RNNs, LSTMs, sequence modeling
- [ ] Day 066 (2027-03-03): NLP preprocessing, word embeddings
- [ ] Day 067 (2027-03-04): Attention, queries/keys/values
- [ ] Day 068 (2027-03-05): Multi-head attention, masking, positions
- [ ] Day 069 (2027-03-06): Small educational Transformer component; test tensor shapes/masking; complete deep-learning mini-project from prior labs
- [ ] Day 070 (2027-03-07): RECOVERY — deep learning project review and assessment

## LLM engineering

- [ ] Day 071 (2027-03-08): Model families, pretraining, instruction tuning
- [ ] Day 072 (2027-03-09): Tokenization, BPE, vocabulary
- [ ] Day 073 (2027-03-10): Autoregressive inference
- [ ] Day 074 (2027-03-11): Temperature, top-k, top-p, decoding
- [ ] Day 075 (2027-03-12): APIs, SDKs, rate limits, retries, provider adapter and model selection
- [ ] Day 076 (2027-03-13): Prompting, few-shot, structured outputs, JSON schemas, validation and failure cases
- [ ] Day 077 (2027-03-14): RECOVERY — LLM fundamentals assessment, review V1 provider/prompt
- [ ] Day 078 (2027-03-15): Function calling and tool execution; refine V1 tool validation
- [ ] Day 079 (2027-03-16): Context engineering, windows, caching, routing
- [ ] Day 080 (2027-03-17): Hugging Face, Ollama, local models; compare latency, licensing and cost with hosted models
- [ ] Day 081 (2027-03-18): SFT, LoRA, QLoRA (foundation; a small experiment if compute allows, compare against RAG/prompt baseline)
- [ ] Day 082 (2027-03-19): Quantization, distillation, preference alignment (foundation)
- [ ] Day 083 (2027-03-20): Multimodal vision/audio (foundation); V2 release preparation, upgraded provider, structured output and eval comparison
- [ ] Day 084 (2027-03-21): RECOVERY / MILESTONE — LLM assessment and V2 demonstration

## Production RAG

- [ ] Day 085 (2027-03-22): RAG architecture; compare V1 baseline to target
- [ ] Day 086 (2027-03-23): Embedding models and vector representations
- [ ] Day 087 (2027-03-24): Cosine similarity, L2, inner product
- [ ] Day 088 (2027-03-25): FAISS, exact and approximate search
- [ ] Day 089 (2027-03-26): HNSW, IVF, index trade-offs
- [ ] Day 090 (2027-03-27): pgvector and vector databases; store embeddings and query
- [ ] Day 091 (2027-03-28): RECOVERY — retrieval and embeddings revision
- [ ] Day 092 (2027-03-29): Parsing PDFs/OCR, metadata; fixed, recursive and semantic chunking (compare on messy public documents)
- [ ] Day 093 (2027-03-30): Ingestion: batching, incremental re-indexing, updates/deletes, deduplication via stable IDs/hashes, schema drift, validation, retries, idempotency and lineage (implement incrementally through V3)
- [ ] Day 094 (2027-03-31): BM25 and sparse search
- [ ] Day 095 (2027-04-01): Hybrid search and reciprocal rank fusion
- [ ] Day 096 (2027-04-02): Cross-encoder reranking
- [ ] Day 097 (2027-04-03): Query rewriting, expansion, decomposition, context compression (compare against baseline)
- [ ] Day 098 (2027-04-04): RECOVERY — retrieval evaluation, ingestion gap checks
- [ ] Day 099 (2027-04-05): Citations, grounding, abstention; conflicting/outdated sources
- [ ] Day 100 (2027-04-06): Conversational RAG, session history; metadata filters and retrieval-time ACL enforcement, test disallowed documents
- [ ] Day 101 (2027-04-07): Recall@k, precision@k, MRR, nDCG
- [ ] Day 102 (2027-04-08): Ragas and custom evaluation; realistic golden dataset with negative and permission-boundary cases
- [ ] Day 103 (2027-04-09): V3 Documentation Assistant integration: lineage, freshness, deduplication, incremental updates/deletes, retrieval ACLs and hybrid search
- [ ] Day 104 (2027-04-10): V3 release preparation: API, ingestion failure recovery, eval comparison, deployment/demo, README and architecture
- [ ] Day 105 (2027-04-11): RECOVERY / MILESTONE — project review, RAG assessment, verify V3 release criteria

## Agents and MCP

- [ ] Day 106 (2027-04-12): Agents versus workflows; explicit state-machine architecture
- [ ] Day 107 (2027-04-13): Tool schemas, validation, authorization and execution contracts
- [ ] Day 108 (2027-04-14): Build a pure-Python bounded agent loop first: state, tool calling, retry and max-step limits; tests
- [ ] Day 109 (2027-04-15): LangChain composable pipelines; compare to framework-free implementation
- [ ] Day 110 (2027-04-16): LangGraph nodes, edges, state; map existing agent to graph
- [ ] Day 111 (2027-04-17): Conditional routing, cycles, termination and error recovery
- [ ] Day 112 (2027-04-18): RECOVERY — compare Python and framework implementations
- [ ] Day 113 (2027-04-19): Checkpointing, durable execution, short/long-term memory (small persistence exercise)
- [ ] Day 114 (2027-04-20): Human approvals, interruptions, permission boundaries
- [ ] Day 115 (2027-04-21): Parallel tools, threading vs multiprocessing, async/await and cancellation; bounded concurrency
- [ ] Day 116 (2027-04-22): Multi-agent coordination (foundation)
- [ ] Day 117 (2027-04-23): Failures, retries, budgets, recovery; inject failures in existing agent
- [ ] Day 118 (2027-04-24): MCP hosts, clients, servers, tools, resources, prompts
- [ ] Day 119 (2027-04-25): RECOVERY — MCP conceptual assessment and tool contract revision
- [ ] Day 120 (2027-04-26): MCP transports, authentication, security
- [ ] Day 121 (2027-04-27): Build and test custom MCP server
- [ ] Day 122 (2027-04-28): GitHub API and permission boundaries; read-only default
- [ ] Day 123 (2027-04-29): GitHub Engineering Agent architecture and safe test fixtures
- [ ] Day 124 (2027-04-30): GitHub Engineering Agent implementation using prior labs
- [ ] Day 125 (2027-05-01): GitHub Engineering Agent evaluation, demo and deployment preparation
- [ ] Day 126 (2027-05-02): RECOVERY / MILESTONE — evaluate, document and verify agent release

## Production AI and LLMOps

- [ ] Day 127 (2027-05-03): Evaluation strategy and acceptance criteria
- [ ] Day 128 (2027-05-04): Golden datasets, annotation, regression; expand existing eval suites
- [ ] Day 129 (2027-05-05): Deterministic metrics, LLM judges
- [ ] Day 130 (2027-05-06): Judge bias, calibration, human evaluation
- [ ] Day 131 (2027-05-07): DeepEval, automated evals and CI checks; agent tool/trajectory metrics
- [ ] Day 132 (2027-05-08): Hallucination, faithfulness, factuality; agent trajectory and tool accuracy assessment
- [ ] Day 133 (2027-05-09): RECOVERY — eval error analysis and gaps
- [ ] Day 134 (2027-05-10): Direct and indirect prompt injection
- [ ] Day 135 (2027-05-11): Exfiltration, least privilege, sandboxing
- [ ] Day 136 (2027-05-12): PII, privacy, governance
- [ ] Day 137 (2027-05-13): Guardrails, filtering, output validation
- [ ] Day 138 (2027-05-14): Red teaming and threat modeling; safely test own apps
- [ ] Day 139 (2027-05-15): Logging, metrics, tracing; LangSmith and OpenTelemetry (instrument one request)
- [ ] Day 140 (2027-05-16): RECOVERY — security and observability assessment
- [ ] Day 141 (2027-05-17): Tokens, latency (including TTFT), cost measurement and optimization
- [ ] Day 142 (2027-05-18): Redis, caching, semantic caching; indexing/query plans and DB performance lab
- [ ] Day 143 (2027-05-19): Queues, background jobs, events; idempotency, database transactions, ACID, concurrency
- [ ] Day 144 (2027-05-20): Rate limiting, backpressure, circuit breakers; async API streaming and pagination
- [ ] Day 145 (2027-05-21): Serving, batching, GPU fundamentals
- [ ] Day 146 (2027-05-22): vLLM, KV cache, inference optimization; distributed inference/parallelism (foundation; conceptual if hardware unavailable)
- [ ] Day 147 (2027-05-23): RECOVERY — serving and reliability review
- [ ] Day 148 (2027-05-24): CI/CD, GitHub Actions, automated tests; versioned release
- [ ] Day 149 (2027-05-25): Cloud IAM, networking, compute, storage
- [ ] Day 150 (2027-05-26): Deployment, secrets, infrastructure basics, backups and recovery
- [ ] Day 151 (2027-05-27): Kubernetes and horizontal scaling (foundation: local or conceptual, not a production cluster requirement)
- [ ] Day 152 (2027-05-28): Monitoring, drift, alerts, incidents and SLOs
- [ ] Day 153 (2027-05-29): Model/prompt versioning, rollback, releases; production readiness report
- [ ] Day 154 (2027-05-30): RECOVERY — production AI assessment

## Capstone and career

- [ ] Day 155 (2027-05-31): Customer Support and Operations Platform requirements and architecture
- [ ] Day 156 (2027-06-01): Data model, threat model; SQLAlchemy ORM, Alembic migrations and tests using prior database knowledge
- [ ] Day 157 (2027-06-02): Backend/authentication: authorization, JWT, password hashing, secure defaults; implement and test permission boundaries
- [ ] Day 158 (2027-06-03): Knowledge ingestion with V3 pipeline reuse
- [ ] Day 159 (2027-06-04): Hybrid retrieval, reranking, ACLs
- [ ] Day 160 (2027-06-05): Grounded generation, citations, abstention
- [ ] Day 161 (2027-06-06): RECOVERY — capstone integration checks and gaps
- [ ] Day 162 (2027-06-07): Support agent, approved tools, ticket management and workflows (reuse agent foundations)
- [ ] Day 163 (2027-06-08): Human escalation and approval
- [ ] Day 164 (2027-06-09): Conversation state and memory
- [ ] Day 165 (2027-06-10): Jobs, caching, streaming
- [ ] Day 166 (2027-06-11): Frontend integration, UX
- [ ] Day 167 (2027-06-12): Evaluation datasets, benchmarks; include security and privacy failure cases
- [ ] Day 168 (2027-06-13): RECOVERY — capstone safety audit and remediation
- [ ] Day 169 (2027-06-14): Integration, load, recovery and security/privacy tests (prompt injection and access-control regression)
- [ ] Day 170 (2027-06-15): Observability, cost optimization
- [ ] Day 171 (2027-06-16): Docker, CI/CD, cloud deployment
- [ ] Day 172 (2027-06-17): Monitoring, documentation
- [ ] Day 173 (2027-06-18): Demo and architecture review
- [ ] Day 174 (2027-06-19): AI system design interview
- [ ] Day 175 (2027-06-20): RECOVERY — Python and DSA assessment; prioritize remaining gaps
- [ ] Day 176 (2027-06-21): ML, DL, LLM interview assessment
- [ ] Day 177 (2027-06-22): RAG, agents, production assessment
- [ ] Day 178 (2027-06-23): Resume, portfolio, demos; refine existing materials
- [ ] Day 179 (2027-06-24): Full mock and final gap remediation
- [ ] Day 180 (2027-06-25): Final capstone defense and assessment; publish final project when criteria pass

## Cross-cutting coverage checks

- Software: complexity, Git branching and conflicts, testing, secure coding, API pagination and idempotency, database concurrency, dependency management.
- ML: reproducibility, class imbalance, data leakage, baseline comparisons, fairness and explainability; deep learning: initialization, gradient stability, transfer learning and checkpointing.
- LLMs: model selection, licensing, inference tradeoffs, structured output failures, fine-tuning evaluation, responsible AI; RAG: access control, deletion, freshness, multilingual retrieval and citation correctness, data lineage, deduplication, schema drift, incremental re-indexing and reconciliation.
- Agents: bounded execution, tool authorization, untrusted inputs, idempotency, audit trails and recovery; production: SLOs, load testing, backups, rollback, cost and privacy.
- Track each topic as pending, learned, practiced, assessed, or revision needed in learning logs. Advanced research-scale pretraining and specialized RL are follow-on study, not promised mastery within 180 days.
