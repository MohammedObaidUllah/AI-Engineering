# AI Engineering — 180-Day Learning Journey

A structured, hands-on journey towards becoming an AI Engineer, focusing on software engineering, Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), autonomous agents, and production-ready AI systems.

## Objectives

- Develop strong software engineering fundamentals.
- Build reliable and scalable AI applications.
- Understand LLMs, context engineering, and production RAG.
- Develop autonomous AI agents and MCP integrations.
- Learn AI evaluation, guardrails, observability, and deployment.
- Build a portfolio of production-oriented AI projects.

## Roadmap

**Start Date:** December 28, 2026  
**Target Completion:** June 25, 2027  
**Duration:** 180 Days

**Progress:** 6/180 days completed (3.33%, as of January 2, 2027).

[Full day-by-day syllabus and checklist](SYLLABUS.md)

| Phase | Days | Focus | Status |
|---|---|---|---|
| 1 | 001–035 | Software engineering | In progress |
| 2 | 036–056 | Mathematics and machine learning | Pending |
| 3 | 057–070 | Deep learning | Pending |
| 4 | 071–084 | LLM engineering | Pending |
| 5 | 085–105 | Production RAG | Pending |
| 6 | 106–126 | Agents and MCP | Pending |
| 7 | 127–154 | Production AI and LLMOps | Pending |
| 8 | 155–180 | Capstone and career preparation | Pending |

### Milestones and early career preparation

| Day | Target | Milestone |
|---|---|---|
| 014 | Jan 10 | Initial technical résumé |
| 028 | Jan 24 | GitHub portfolio and V1 progress review |
| 035 | Jan 31 | V1: minimal AI Documentation Assistant — FastAPI, PostgreSQL, basic retrieval with citations, one Python tool and evaluation |
| 055 | Feb 20 | End-to-end ML project |
| 070 | Mar 7 | Deep learning mini-project review |
| 084 | Mar 21 | V2: improved LLM application and measured comparison with V1 |
| 105 | Apr 11 | V3: Intelligent Documentation Assistant — hybrid retrieval, reranking, enterprise ingestion and access controls |
| 126 | May 2 | AI GitHub Engineering Agent |
| 180 | Jun 25 | AI Customer Support and Operations Platform |

Start applying to suitable roles from February onward while continuing the curriculum. V1 targets a free or low-cost deployment; a reproducible local Docker demo is acceptable if live deployment is impractical. All milestone dates are targets, not guarantees of employment or mastery.

## Technology Stack

### Currently Learning

- Python
- Git and GitHub

### V1 stack (planned)

Python, FastAPI, Pydantic, PostgreSQL, Gemini API (subject to free-tier availability), simple keyword retrieval, pure-Python tool calling, pytest, JSON evaluation script and Docker. No agent framework or vector database is required for V1.

### Later Technologies (planned)

- NumPy, Pandas, scikit-learn, PyTorch
- Hugging Face, FAISS
- Redis, OpenTelemetry, GitHub Actions
- FastAPI
- Pydantic
- PostgreSQL and pgvector
- Docker
- LLM APIs
- Ollama
- LangGraph
- Model Context Protocol (MCP)
- pytest
- Ragas and DeepEval
- LangSmith

## Projects

### Foundation Projects

| Project | Description | Status |
|---|---|---|
| [Study Session Tracker](Python/study-tracker/) | Python CLI application for recording and managing study sessions with JSON persistence and invalid-JSON handling | Completed |
| [Text Analyzer](Python/text-analyzer/) | Python CLI tool for text normalization, word counts, frequencies, and word-length statistics | Completed |
| [Student Grade Analyzer](Python/collections/grade_analyzer.py) | Student averages, topper, pass filtering, class average and deep-copy backups | Completed |

### Planned Portfolio Projects

1. **Intelligent Documentation Assistant** — Living project: V1 (Day 35) simple retrieval, citations and tool calling; V2 (Day 84) stronger LLM integration; V3 (Day 105) hybrid RAG, reranking, enterprise data ingestion, access controls and evaluations.
2. **AI GitHub Engineering Agent** — MCP-powered agent with tool calling and human-in-the-loop approval.
3. **AI Customer Support and Operations Platform** — End-to-end AI application with retrieval, agents, evaluations, and deployment.

## Repository Structure

```text
AI-Engineering/
├── README.md
├── SYLLABUS.md
├── learning-logs/
│   ├── day-001.md
│   ├── day-002.md
│   ├── day-003.md
│   ├── day-004.md
│   ├── day-005.md
│   └── day-006.md
├── Python/
│   ├── collections/
│   │   ├── group_by_length.py
│   │   ├── word_frequencies.py
│   │   ├── grade_analyzer.py
│   │   ├── valid_anagram.py
│   │   ├── group_anagrams.py
│   │   ├── fibonacci.py
│   │   └── two_sum.py
│   ├── functions/
│   │   ├── decorator.py
│   │   ├── recursion.py
│   │   ├── functional_practice.py
│   │   └── generator.py
│   ├── study-tracker/
│   │   ├── README.md
│   │   └── main.py
│   └── text-analyzer/
│       ├── README.md
│       └── main.py
└── projects/
```


## Learning Progress

| Day | Date | Topics | Learning Log |
|---|---|---|---|
| 001 | Dec 28, 2026 | AI Engineering & Python Foundations | [Day 001](learning-logs/day-001.md) |
| 002 | Dec 29, 2026 | Python data structures, text processing, complexity analysis, Text Analyzer, testing & mock interview | [Day 002](learning-logs/day-002.md) |
| 003 | Dec 30, 2026 | Tuples, copying, comprehensions, Grade Analyzer, anagram problems and complexity | [Day 003](learning-logs/day-003.md) |
| 004 | Dec 31, 2026 | Functions, scope, closures, decorators, recursion, Fibonacci and mock interview | [Day 004](learning-logs/day-004.md) |
| 005 | Jan 1, 2027 | Iterators, generators, functional programming, Two Sum and mock interview | [Day 005](learning-logs/day-005.md) |

| 006 | Jan 2, 2027 | Exceptions, files, JSON, CSV, pathlib and CLI persistence | [Day 006](learning-logs/day-006.md) |

### Proficiency tracking

L0 — Pending; L1 — Foundation; L2 — Application; L3 — Production. Completion is separate from proficiency.

| Day 003 topic | Current level (provisional) |
|---|---|
| Tuples, comprehensions and frequency counting | L2 |
| Grade Analyzer and assertion testing | L2 |
| Shallow/deep copy, hash collisions and complexity analysis | L1 |
| Group Anagrams (guided implementation) | L1 |

| Day 004 topic | Current level (provisional) |
|---|---|
| Functions, scope and argument handling | L2 |
| Closures and decorators | L2 |
| Recursion and Fibonacci implementation | L2 |
| Recursive complexity analysis | L1 |

| Day 005 topic | Current level (provisional) |
|---|---|
| Lambda, map, filter, reduce | L2 |
| Generators | L2 |
| Iterator protocol and exhaustion | L1 |
| Two Sum and complexity | L2 |

| Day 006 topic | Current level (provisional) |
|---|---|
| JSON persistence, file modes and path handling (guided implementation and testing) | L2 |
| Exception handling and CSV | L1 |

## Learning Methodology

- Learn concepts from first principles.
- Implement concepts through hands-on coding.
- Build practical projects independently.
- Test applications against edge cases.
- Participate in technical mock interviews.
- Document mistakes, improvements, and lessons learned.
- Reserve every seventh day for lighter revision, remediation and assessment; no new heavy modules.
- Track completion separately from topic proficiency: L0 (pending), L1 (foundation), L2 (application), L3 (production); record evidence and revision needs in daily logs.
- Review topics after 1, 7 and 30 days, and revise the syllabus only at weekly audits based on actual progress.
- Learn framework-independent fundamentals before adding libraries; use realistic data, repeatable tests, evaluation metrics and failure cases.
- Prefer free/low-cost tooling and iterate on a living project instead of accumulating disconnected demos.
- Prepare résumé and portfolio early; begin suitable job applications from February onward.

## Roadmap Reference

This learning journey is inspired by CodeWithHarry's 2027 AI Engineer Roadmap and adapted into a structured daily learning plan.

- [AI Engineer Roadmap 2027 — Video](https://www.youtube.com/watch?v=qi95XCEGgrA)
- [180-Day AI Engineer Roadmap Checklist](https://drive.google.com/file/d/1wMiFfcaeXe661x6rj5PkZ8wXac2K_UXz/view)

---

**Learn. Implement. Test. Improve. Repeat.**