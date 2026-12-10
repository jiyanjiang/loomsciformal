#!/usr/bin/env python3
"""Check that every theorem ID maps to existing Lean declarations.

This is intentionally a small, dependency-free bridge between the Python
agent data and the Lean package. It does not replace statement review.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEAN = ROOT / "lean"
DATA = ROOT / "data/en/mechanisms.json"
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def lake_command() -> str:
    candidate = Path.home() / ".elan/bin/lake"
    return str(candidate) if candidate.exists() else "lake"


def main() -> int:
    payload = json.loads(DATA.read_text(encoding="utf-8"))
    declarations: list[str] = []
    for mechanism in payload.get("mechanisms", []):
        for law in mechanism.get("laws", []):
            names = law.get("lean_declarations") or []
            if not names:
                print(f"missing lean_declarations: {law.get('id')}", file=sys.stderr)
                return 1
            declarations.extend(names)

    if not declarations:
        print("no Lean declarations found", file=sys.stderr)
        return 1

    lake = lake_command()
    build = subprocess.run(
        [lake, "build"],
        cwd=LEAN,
        text=True,
        capture_output=True,
    )
    if build.returncode != 0:
        print(build.stdout)
        print(build.stderr, file=sys.stderr)
        return build.returncode

    source = "import LoomSciPhys\n\n" + "\n".join(
        f"#print axioms {name}" for name in declarations
    ) + "\n"

    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".lean", prefix="loomsciphys-axioms-", dir=LEAN, delete=False
    ) as handle:
        handle.write(source)
        temp_path = Path(handle.name)

    try:
        check = subprocess.run(
            [lake, "env", "lean", str(temp_path)],
            cwd=LEAN,
            text=True,
            capture_output=True,
        )
    finally:
        temp_path.unlink(missing_ok=True)

    output = (check.stdout + "\n" + check.stderr).strip()
    if check.returncode != 0:
        print(output, file=sys.stderr)
        return check.returncode
    if "error:" in output or "unknown identifier" in output:
        print(output, file=sys.stderr)
        return 1
    if "sorryAx" in output or "admit" in output or "native_decide" in output:
        print(output, file=sys.stderr)
        return 1

    found: set[str] = set()
    for line in output.splitlines():
        if "depends on axioms:" not in line:
            continue
        names = line.split("[", 1)[-1].rstrip("]").split(",")
        found.update(name.strip() for name in names if name.strip())

    unexpected = found - ALLOWED_AXIOMS
    if unexpected:
        print(f"unexpected axioms: {sorted(unexpected)}", file=sys.stderr)
        return 1

    print(f"lean declarations: {len(declarations)}")
    print(f"axioms: {sorted(found)}")
    print("statement mapping: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
