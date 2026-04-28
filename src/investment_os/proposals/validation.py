"""Validate proposal JSON files against the JSON Schema."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

try:
    import jsonschema
    _JSONSCHEMA_AVAILABLE = True
except ImportError:
    _JSONSCHEMA_AVAILABLE = False

_SCHEMAS_DIR = Path(__file__).parents[4] / "schemas"


def load_schema(schema_name: str) -> dict[str, Any]:
    """Load a JSON Schema by filename from the schemas/ directory."""
    schema_path = _SCHEMAS_DIR / schema_name
    with schema_path.open(encoding="utf-8") as f:
        return json.load(f)


def validate_proposal(proposal: dict[str, Any]) -> list[str]:
    """Validate a proposal dict against proposal.schema.json.

    Returns a list of error messages. An empty list means valid.
    Raises ImportError if jsonschema is not installed.
    """
    if not _JSONSCHEMA_AVAILABLE:
        raise ImportError("jsonschema is required for validation: pip install jsonschema")

    schema = load_schema("proposal.schema.json")
    validator = jsonschema.Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(proposal), key=lambda e: list(e.path))
    return [e.message for e in errors]
