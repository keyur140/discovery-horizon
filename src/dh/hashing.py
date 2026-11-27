# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""SHA-256 integrity tools.

Every input (items, configs, code) and every output (raw model outputs,
scores, figures) is hashed. Manifests use the same format as the
`sha256sum` command, so anyone can verify a run with:

    sha256sum -c MANIFEST.sha256
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Iterable

CHUNK = 1 << 20  # 1 MiB


def sha256_file(path: str | Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            block = f.read(CHUNK)
            if not block:
                break
            h.update(block)
    return h.hexdigest()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


def sha256_json(obj) -> str:
    """Hash of a canonical JSON encoding (sorted keys, no spaces)."""
    canon = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return sha256_text(canon)


def iter_files(root: Path, exclude: Iterable[str] = ()) -> list[Path]:
    exclude = set(exclude)
    out = []
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        if rel in exclude or any(part in ("__pycache__", ".pytest_cache") for part in p.parts):
            continue
        out.append(p)
    return out


def sha256_tree(root: str | Path, exclude: Iterable[str] = ()) -> tuple[str, dict[str, str]]:
    """Hash every file under root. Returns (tree_hash, {relpath: hash})."""
    root = Path(root)
    files = {p.relative_to(root).as_posix(): sha256_file(p) for p in iter_files(root, exclude)}
    tree = sha256_json(files)
    return tree, files


def write_manifest(root: str | Path, name: str = "MANIFEST.sha256") -> Path:
    """Write a sha256sum-compatible manifest of every file under root."""
    root = Path(root)
    _, files = sha256_tree(root, exclude=[name])
    lines = [f"{h}  {rel}" for rel, h in files.items()]
    out = root / name
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out


def verify_manifest(root: str | Path, name: str = "MANIFEST.sha256") -> list[str]:
    """Return a list of problems (empty list = everything verified)."""
    root = Path(root)
    problems = []
    listed = set()
    for line in (root / name).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        h, rel = line.split("  ", 1)
        listed.add(rel)
        p = root / rel
        if not p.exists():
            problems.append(f"MISSING  {rel}")
        elif sha256_file(p) != h:
            problems.append(f"CHANGED  {rel}")
    for p in iter_files(root, exclude=[name]):
        rel = p.relative_to(root).as_posix()
        if rel not in listed:
            problems.append(f"UNLISTED {rel}")
    return problems
