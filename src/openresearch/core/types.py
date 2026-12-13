"""Shared type aliases and enums."""

from __future__ import annotations

from enum import Enum
from typing import Any

JSONDict = dict[str, Any]


class HypothesisOrigin(str, Enum):
    """Where a hypothesis comes from. AI output must never be mixed with literature facts."""

    LITERATURE = "literature"
    AI_GENERATED = "ai_generated"
    HUMAN = "human"


class ApprovalStatus(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
