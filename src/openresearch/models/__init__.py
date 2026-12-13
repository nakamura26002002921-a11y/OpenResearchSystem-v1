"""Vendor-independent LLM interfaces."""

from openresearch.models.interfaces import LLMProvider, Message, ModelRequest, ModelResponse

__all__ = ["LLMProvider", "Message", "ModelRequest", "ModelResponse"]
