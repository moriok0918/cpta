#!/usr/bin/env python3
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def validate_schema(instance, schema, path="$"):
    errors = []
    expected = schema.get("type")
    type_map = {"object": dict, "array": list, "string": str, "integer": int, "number": (int, float), "boolean": bool}
    if expected and not isinstance(instance, type_map[expected]):
        return [f"{path}: expected {expected}"]
    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{path}: not in enum")
    if expected == "object":
        for key in schema.get("required", []):
            if key not in instance:
                errors.append(f"{path}: missing {key}")
        for key, subschema in schema.get("properties", {}).items():
            if key in instance:
                errors += validate_schema(instance[key], subschema, f"{path}.{key}")
    if expected == "array" and "items" in schema:
        for index, item in enumerate(instance):
            errors += validate_schema(item, schema["items"], f"{path}[{index}]")
    return errors


def main() -> int:
    for path in sorted(ROOT.rglob("*.json")):
        json.loads(path.read_text(encoding="utf-8"))
    checks = [
        ("references/profiles/tax-accountants.json", "schemas/tax-accountant-persona.schema.json", True),
        ("references/profiles/client-personas.json", "schemas/client-persona.schema.json", True),
        ("references/profiles/example-office.json", "schemas/office.schema.json", False),
        ("references/profiles/example-clients.json", "schemas/client.schema.json", True),
    ]
    for data_path, schema_path, is_list in checks:
        data = json.loads((ROOT / data_path).read_text(encoding="utf-8"))
        schema = json.loads((ROOT / schema_path).read_text(encoding="utf-8"))
        instances = data if is_list else [data]
        for instance in instances:
            errors = validate_schema(instance, schema)
            if errors:
                raise SystemExit(f"schema validation failed for {data_path}: {errors}")
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests"],
        cwd=ROOT,
        text=True,
        capture_output=True,
    )
    sys.stdout.write(result.stdout)
    sys.stderr.write(result.stderr)
    if result.returncode:
        return result.returncode
    print("OK: cpta deterministic checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
