# OpenResearchSystem — Agent Instructions

## 1. Mission

Build a reproducible, extensible research automation system.

The long-term system should support:

1. Scientific literature ingestion.
2. Structured knowledge extraction.
3. LLM Wiki construction.
4. Research hypothesis generation.
5. Experiment planning.
6. Controlled computational experiments.
7. Result analysis.
8. Knowledge base updates.
9. Evaluation and improvement of research workflows.

The system must preserve scientific provenance and reproducibility.

## 2. Core Architecture Principles

- Keep the core independent of specific AI vendors.
- OpenCode is a development tool, not the system architecture.
- OpenRouter is an optional LLM gateway.
- GROMACS is an experiment engine adapter, not the core.
- External services must be replaceable through interfaces.
- Prefer open and documented data formats.
- Preserve source information and provenance.
- Never treat AI-generated claims as established scientific facts without evidence.

## 3. Technology Policy

Initial technology choices:

- Python 3.10+
- uv
- pytest
- Ruff
- JSON Schema Draft 2020-12
- YAML
- Markdown
- Git

Future components may include:

- PostgreSQL
- SQLite
- BM25
- Vector databases
- Knowledge Graphs
- GraphRAG
- Docker
- GROMACS

Do not introduce these dependencies without a design review.

## 4. Knowledge System

The knowledge system must distinguish:

- Original papers
- Extracted text
- Source passages
- Scientific claims
- Evidence
- Concepts
- Hypotheses
- Experiment plans
- Experiment results
- Analysis reports

Every important scientific claim should be traceable to its source.

Do not depend on hidden PDF-processing pipelines of external AI tools.

PDF extraction, OCR, parsing, chunking, and indexing should eventually be implemented as independent components.

## 5. Retrieval Architecture

Do not assume one retrieval method is universally optimal.

Keep retrieval methods replaceable:

- BM25
- Dense retrieval
- Hybrid retrieval
- Graph-based retrieval

Evaluate retrieval quality using reproducible datasets and metrics.

## 6. Agent Architecture

Future agents may include:

- Literature Review Agent
- Knowledge Extraction Agent
- Hypothesis Generation Agent
- Experiment Planning Agent
- Experiment Analysis Agent
- Research Orchestrator
- Meta-Agent

Agents must communicate through structured, validated artifacts.

## 7. Experiment System

The experiment system must be independent of individual simulation engines.

GROMACS will be the first planned adapter.

Never execute an experiment automatically because an LLM requested it.

Before execution, require:

1. Schema validation.
2. Explicit human approval.
3. Resource limits.
4. Execution isolation.
5. Timeout configuration.
6. Logging.
7. Result provenance.

## 8. Security

- Never commit API keys.
- Never commit passwords or tokens.
- Never put secrets in source code.
- Keep `.env` out of Git.
- Never execute arbitrary LLM-generated shell commands.
- Do not automatically execute generated experiment scripts.
- Keep large datasets and paper PDFs outside Git by default.

## 9. Development Rules

- Implement in small phases.
- Inspect the repository before modifying files.
- Explain the implementation plan before substantial changes.
- Add tests for new functionality.
- Run tests after modifications.
- Update documentation when architecture changes.
- Do not silently change existing data formats.
- Do not invent experimental results or scientific citations.

## 10. Initial Development Boundary

The first phase should implement only:

- Project structure.
- Python package skeleton.
- CLI foundation.
- Experiment plan schema.
- Schema validation.
- Vendor-neutral LLM interface.
- Vendor-neutral experiment runner interface.
- Unit tests.

Do NOT implement yet:

- PDF processing.
- RAG.
- Vector databases.
- Knowledge Graph.
- Live LLM API calls.
- Automatic shell execution.
- GROMACS execution.
- Autonomous experiment execution.
- Automatic self-modification.

## 11. Definition of Done

A task is complete only when:

- Implementation is documented.
- Tests pass.
- Data formats are validated.
- Secrets are protected.
- Scientific provenance is preserved.
- Safety implications are reviewed.
