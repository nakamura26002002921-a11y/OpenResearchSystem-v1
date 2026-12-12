# OpenResearchSystem

A vendor-independent research automation platform.

The goal is to build an integrated research system that connects:

- Scientific literature
- Knowledge extraction
- LLM Wiki
- Research hypothesis generation
- Experiment planning
- Computational experiments
- Result analysis
- Knowledge updates
- Meta-level workflow optimization

## Project Status

Early foundation stage.

This project is not yet an autonomous research system.

## Design Philosophy

The core research system must remain independent of specific AI vendors.

OpenCode is used as a development interface.

OpenRouter is an optional model gateway.

GROMACS is planned as the first computational experiment adapter.

The system should remain usable even if these tools are replaced.

## Main Architecture

### A. Knowledge System

- Paper ingestion
- PDF extraction
- Text processing
- Knowledge extraction
- RAG
- Knowledge Graph
- LLM Wiki

### B. Agent System

- Literature Review Agent
- Hypothesis Generation Agent
- Experiment Planning Agent
- Analysis Agent
- Research Orchestrator

### C. Experiment System

- Experiment definitions
- Experiment scheduling
- Execution control
- Engine adapters
- Result collection
- Result analysis

### D. Meta-Agent

- Workflow evaluation
- Agent evaluation
- Retrieval evaluation
- Experiment strategy improvement

### E. Infrastructure

- Python
- Git
- JSON Schema
- Database
- Storage
- Docker

## Repository Structure

```text
OpenResearchSystem/
├── AGENTS.md
├── README.md
├── pyproject.toml
├── .gitignore
├── .env.example
├── opencode.json
├── configs/
├── docs/
├── examples/
├── knowledge/
├── schemas/
├── src/
├── tests/
├── workflows/
└── scripts/
```

## Requirements

- Ubuntu 22.04 LTS
- Python 3.10+
- uv
- Git
- OpenCode

OpenRouter API access will be configured separately.

## Installation

```bash
uv sync --all-groups --extra validation
uv run pytest
```

## Experiment Plan Validation

```bash
uv run openresearch validate-plan examples/experiment-plan.example.json
```

## Development Policy

Read AGENTS.md before modifying the project.

All changes must be tested.

Never execute LLM-generated commands without explicit human approval.

## Data Policy

Git should contain:

- Source code
- Documentation
- Schemas
- Configuration templates
- Small synthetic test data

Git should not contain by default:

- API keys
- Private credentials
- Large simulation outputs
- Raw datasets
- Copyrighted paper PDFs

## Roadmap

See:

- docs/architecture.md
- docs/development-roadmap.md
