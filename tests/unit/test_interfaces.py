from __future__ import annotations

import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from openresearch.core.types import ApprovalStatus, HypothesisOrigin
from openresearch.experiments.interfaces import (
    ExperimentPlan,
    ExperimentRunner,
    ExperimentRunResult,
    RunStatus,
)
from openresearch.models.interfaces import LLMProvider, Message, ModelRequest, ModelResponse

ROOT = Path(__file__).resolve().parents[2]


def test_model_request_and_response() -> None:
    req = ModelRequest(messages=(Message("user", "hello"),), model="m", max_tokens=10)
    resp = ModelResponse(content="hi", model="m", provider="fake")
    assert req.messages[0].role == "user"
    assert resp.provider == "fake"


@pytest.mark.parametrize(
    "kwargs", [{"messages": ()}, {"messages": (Message("user", "x"),), "temperature": 5.0}]
)
def test_model_request_validation(kwargs: dict[str, object]) -> None:
    with pytest.raises(ValueError):
        ModelRequest(**kwargs)  # type: ignore[arg-type]


class FakeProvider:
    name = "fake"

    def complete(self, request: ModelRequest) -> ModelResponse:
        return ModelResponse(content="ok", model=request.model or "default", provider=self.name)


def test_llm_provider_protocol() -> None:
    provider = FakeProvider()
    assert isinstance(provider, LLMProvider)
    out = provider.complete(ModelRequest(messages=(Message("user", "q"),)))
    assert out.content == "ok"


def test_experiment_plan_from_example() -> None:
    data = json.loads((ROOT / "examples" / "experiment-plan.example.json").read_text("utf-8"))
    plan = ExperimentPlan.from_dict(data)
    assert plan.engine == "gromacs"
    assert plan.hypothesis_origin is HypothesisOrigin.AI_GENERATED
    assert plan.approval_status is ApprovalStatus.PENDING
    assert not plan.is_approved


class FakeRunner:
    engine = "fake"

    def validate(self, plan: ExperimentPlan) -> list[str]:
        return [] if plan.engine == self.engine else ["engine mismatch"]

    def run(self, plan: ExperimentPlan) -> ExperimentRunResult:
        if not plan.is_approved:
            return ExperimentRunResult(
                plan_id=plan.plan_id,
                status=RunStatus.NOT_APPROVED,
                started_at="2026-01-01T00:00:00Z",
            )
        return ExperimentRunResult(
            plan_id=plan.plan_id, status=RunStatus.SUCCEEDED, started_at="2026-01-01T00:00:00Z"
        )


def test_experiment_runner_protocol_and_approval_gate() -> None:
    runner = FakeRunner()
    assert isinstance(runner, ExperimentRunner)
    plan = ExperimentPlan(
        plan_id="p1",
        title="t",
        engine="fake",
        hypothesis_statement="h",
        hypothesis_origin=HypothesisOrigin.HUMAN,
    )
    assert runner.validate(plan) == []
    assert runner.run(plan).status is RunStatus.NOT_APPROVED


@pytest.mark.parametrize(
    "name", ["paper.schema.json", "experiment-plan.schema.json", "experiment-result.schema.json"]
)
def test_schemas_are_valid_draft_2020_12(name: str) -> None:
    schema = json.loads((ROOT / "schemas" / name).read_text("utf-8"))
    assert schema["$schema"] == "https://json-schema.org/draft/2020-12/schema"
    Draft202012Validator.check_schema(schema)


def test_literature_claim_requires_evidence() -> None:
    schema = json.loads((ROOT / "schemas" / "paper.schema.json").read_text("utf-8"))
    validator = Draft202012Validator(schema)
    base = {"paper_id": "p", "title": "T"}
    bad = {**base, "claims": [{"claim_id": "c1", "text": "x", "kind": "literature_fact"}]}
    good_ai = {**base, "claims": [{"claim_id": "c2", "text": "x", "kind": "ai_hypothesis"}]}
    assert list(validator.iter_errors(bad))
    assert not list(validator.iter_errors(good_ai))
