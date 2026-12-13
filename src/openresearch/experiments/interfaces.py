"""Engine-neutral experiment interfaces. GROMACS etc. plug in as adapters later."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Protocol, runtime_checkable

from openresearch.core.types import ApprovalStatus, HypothesisOrigin, JSONDict


class RunStatus(str, Enum):
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELLED = "cancelled"
    NOT_APPROVED = "not_approved"


@dataclass(frozen=True)
class ExperimentPlan:
    """In-memory form of experiment-plan.schema.json."""

    plan_id: str
    title: str
    engine: str
    hypothesis_statement: str
    hypothesis_origin: HypothesisOrigin
    parameters: JSONDict = field(default_factory=dict)
    approval_status: ApprovalStatus = ApprovalStatus.PENDING

    @property
    def is_approved(self) -> bool:
        return self.approval_status is ApprovalStatus.APPROVED

    @classmethod
    def from_dict(cls, data: JSONDict) -> ExperimentPlan:
        """Build from a dict that already passed schema validation."""
        hypothesis = data["hypothesis"]
        return cls(
            plan_id=data["plan_id"],
            title=data["title"],
            engine=data["engine"],
            hypothesis_statement=hypothesis["statement"],
            hypothesis_origin=HypothesisOrigin(hypothesis["origin"]),
            parameters=dict(data.get("parameters", {})),
            approval_status=ApprovalStatus(data["approval"]["status"]),
        )


@dataclass(frozen=True)
class ExperimentRunResult:
    """In-memory form of experiment-result.schema.json."""

    plan_id: str
    status: RunStatus
    started_at: str
    finished_at: str | None = None
    output_paths: tuple[str, ...] = ()
    metrics: dict[str, float | str | bool] = field(default_factory=dict)
    message: str = ""


@runtime_checkable
class ExperimentRunner(Protocol):
    """Interface for experiment engines.

    Implementations MUST refuse to run unless ``plan.is_approved`` is true, and MUST NOT
    overwrite existing inputs or outputs.
    """

    engine: str

    def validate(self, plan: ExperimentPlan) -> list[str]:
        """Return a list of problems (empty if the plan is runnable by this engine)."""
        ...

    def run(self, plan: ExperimentPlan) -> ExperimentRunResult:
        """Execute an approved plan."""
        ...
