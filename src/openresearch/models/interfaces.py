"""Provider-neutral LLM interface. No concrete provider is implemented yet."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal, Protocol, runtime_checkable

from openresearch.core.types import JSONDict

Role = Literal["system", "user", "assistant"]


@dataclass(frozen=True)
class Message:
    role: Role
    content: str


@dataclass(frozen=True)
class ModelRequest:
    """A request to any LLM provider."""

    messages: tuple[Message, ...]
    model: str | None = None
    temperature: float = 0.0
    max_tokens: int | None = None
    metadata: JSONDict = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.messages:
            raise ValueError("messages must not be empty")
        if not 0.0 <= self.temperature <= 2.0:
            raise ValueError("temperature must be between 0.0 and 2.0")
        if self.max_tokens is not None and self.max_tokens <= 0:
            raise ValueError("max_tokens must be positive")


@dataclass(frozen=True)
class ModelResponse:
    """A response from any LLM provider."""

    content: str
    model: str
    provider: str
    prompt_tokens: int | None = None
    completion_tokens: int | None = None
    finish_reason: str | None = None
    raw: JSONDict = field(default_factory=dict)


@runtime_checkable
class LLMProvider(Protocol):
    """Common interface implemented by OpenRouter, OpenAI, Anthropic, local LLMs, etc."""

    name: str

    def complete(self, request: ModelRequest) -> ModelResponse:
        """Run a single completion request."""
        ...
