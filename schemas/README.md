# schemas

JSON Schema (Draft 2020-12) definitions for research artifacts.

| File | Describes |
|------|-----------|
| `paper.schema.json` | Structured paper record; claims carry `kind` (`literature_fact` / `ai_hypothesis`) and evidence locators |
| `experiment-plan.schema.json` | Proposed experiment; `approval.required` must be `true` |
| `experiment-result.schema.json` | Outcome of a run, linked to its plan by `plan_id` |

Validate a plan: `uv run openresearch validate-plan examples/experiment-plan.example.json`
