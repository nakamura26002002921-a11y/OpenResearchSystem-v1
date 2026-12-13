"""Command-line interface."""

from __future__ import annotations

import argparse
import json
import os
import sys
from collections.abc import Sequence
from pathlib import Path

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError

from openresearch import __version__

EXIT_OK = 0
EXIT_INVALID = 1  # schema violation
EXIT_ERROR = 2  # missing file, bad JSON, unusable schema


def find_schema_dir() -> Path:
    """Locate the schemas directory (env override, else repository root)."""
    override = os.environ.get("OPENRESEARCH_SCHEMA_DIR")
    if override:
        return Path(override)
    return Path(__file__).resolve().parents[2] / "schemas"


def _load_json(path: Path) -> object:
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        raise _CliError(f"file not found: {path}") from None
    except OSError as exc:
        raise _CliError(f"cannot read {path}: {exc}") from None
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise _CliError(f"invalid JSON in {path}: {exc}") from None


class _CliError(Exception):
    pass


def validate_plan(plan_path: Path) -> int:
    try:
        schema = _load_json(find_schema_dir() / "experiment-plan.schema.json")
        instance = _load_json(plan_path)
    except _CliError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return EXIT_ERROR
    if not isinstance(schema, dict):
        print("error: schema is not a JSON object", file=sys.stderr)
        return EXIT_ERROR
    try:
        Draft202012Validator.check_schema(schema)
    except SchemaError as exc:
        print(f"error: invalid schema: {exc.message}", file=sys.stderr)
        return EXIT_ERROR
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(instance), key=lambda e: list(e.absolute_path))
    if errors:
        print(f"INVALID: {plan_path}", file=sys.stderr)
        for err in errors:
            location = "/".join(str(p) for p in err.absolute_path) or "(root)"
            print(f"  - {location}: {err.message}", file=sys.stderr)
        return EXIT_INVALID
    print(f"OK: {plan_path} is a valid experiment plan")
    return EXIT_OK


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="openresearch",
        description="OpenResearchSystem: vendor-independent research automation foundation.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", metavar="COMMAND")
    vp = sub.add_parser("validate-plan", help="validate an experiment plan JSON file")
    vp.add_argument("path", type=Path, help="path to the experiment plan JSON file")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "validate-plan":
        return validate_plan(args.path)
    parser.print_help()
    return EXIT_OK
