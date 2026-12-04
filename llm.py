"""Shared helpers for reading Claude API responses."""

import logging

logger = logging.getLogger(__name__)


def response_text(response):
    """Return the text of a Claude response.

    Reads blocks by type, not position: newer models can return thinking
    blocks before the text. Raises if the model declined or returned no text.
    """
    if response.stop_reason == "refusal":
        raise RuntimeError(f"{response.model} declined the request")

    text = "".join(block.text for block in response.content if block.type == "text")
    if not text.strip():
        raise RuntimeError(
            f"{response.model} returned no text (stop_reason: {response.stop_reason})"
        )

    if response.stop_reason == "max_tokens":
        logger.warning(f"{response.model} hit max_tokens; output may be cut short")

    return text
