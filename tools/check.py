"""Validate registry records and optionally export the canonical offline snapshot."""

import argparse
import json
import subprocess
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
FORMATS = FormatChecker()
RESOURCE_SCHEMAS = {"bibliography": "bibliography", "coverage": "coverage", "gapEvidence": "gap-evidence"}


def read(path):
    candidate = (ROOT / path).resolve()
    if not candidate.is_relative_to(ROOT):
        raise ValueError(f"Path escapes registry: {path}")
    return json.loads(candidate.read_text(encoding="utf-8"))


def validate(document, schema_name):
    schema = read(f"schemas/{schema_name}.schema.json")
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema, format_checker=FORMATS).validate(document)


def collect():
    manifest = read("registry.json")
    validate(manifest, "registry")
    for resource in manifest["entryPoints"].values():
        if not (ROOT / resource).is_file():
            raise ValueError(f"Missing registry entry point: {resource}")
    catalog = {}
    for path in manifest["catalog"]:
        entries = read(path)["entries"]
        if not entries:
            raise ValueError(f"Empty catalog file: {path}")
        for entry in entries:
            validate(entry, "standard-entry")
            if entry["id"] in catalog:
                raise ValueError(f"Duplicate standard: {entry['id']}")
            catalog[entry["id"]] = entry
    snapshot = {"STANDARDS": {"entries": [catalog[key] for key in sorted(catalog)]}}
    for resource, schema_name in RESOURCE_SCHEMAS.items():
        document = read(manifest["resources"][resource])
        validate(document, schema_name)
        seen = set()
        for entry in document["entries"]:
            key = entry["standardId"] if resource == "bibliography" else entry["standard"]
            if key not in catalog:
                raise ValueError(f"{resource} references unknown standard: {key}")
            identity = (entry["requirement"], key) if resource == "coverage" else entry.get("id", key)
            if identity in seen:
                raise ValueError(f"{resource} has duplicate entry: {identity}")
            seen.add(identity)
        snapshot[resource] = document
    return snapshot


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path)
    args = parser.parse_args()
    snapshot = collect()
    subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"], cwd=ROOT, check=True)
    if args.snapshot:
        args.snapshot.mkdir()
        for name, data in snapshot.items():
            (args.snapshot / f"{name.lower()}.json").write_text(
                json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
    print(f"Registry checks passed for {len(snapshot['STANDARDS']['entries'])} catalog entries.")


if __name__ == "__main__":
    main()
