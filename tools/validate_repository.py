#!/usr/bin/env python3
"""Validate character registry paths and candidate/canonical hashes."""
from pathlib import Path
import hashlib, json, sys
root = Path(__file__).resolve().parents[1]
registry = json.loads((root / "characters/registry.json").read_text(encoding="utf-8"))
errors = []
for character in registry["characters"]:
    for key, hash_key in [("candidate_reference_sheet", "candidate_sha256"), ("reference_sheet", "sha256")]:
        rel = character.get(key)
        expected = character.get(hash_key)
        if not rel:
            continue
        path = root / rel
        if not path.exists():
            errors.append(f"Missing {rel}")
        elif expected and hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            errors.append(f"Hash mismatch {rel}")
    if character["status"] == "approved" and not character.get("reference_sheet"):
        errors.append(f"Approved character has no canonical sheet: {character['id']}")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {len(registry['characters'])} characters registered")
