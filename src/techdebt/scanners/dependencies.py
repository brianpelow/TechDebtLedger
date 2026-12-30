"""Dependency hygiene scanner.

Reports only what the manifest shows: dependencies that are not pinned by a lock
file or an exact version. Package age and known vulnerabilities need a registry
or advisory lookup, which this scanner does not do and does not guess at.
"""

from __future__ import annotations

import json
import re
import tomllib
from pathlib import Path

from techdebt.models.debt import DebtItem, DependencyDebt

PYTHON_LOCKS = ("uv.lock", "poetry.lock", "pdm.lock", "Pipfile.lock")
NODE_LOCKS = ("package-lock.json", "yarn.lock", "pnpm-lock.yaml", "bun.lock")
_REQUIREMENT = re.compile(r"^([A-Za-z0-9][A-Za-z0-9._-]*)(?:\[[^\]]*\])?\s*([^;#]*)")


def scan_dependencies(repo_path: Path) -> list[DependencyDebt]:
    """Find dependencies whose resolved version is not recorded anywhere."""
    debts: list[DependencyDebt] = []
    python_locked = any((repo_path / name).exists() for name in PYTHON_LOCKS)

    pyproject = repo_path / "pyproject.toml"
    if pyproject.exists() and not python_locked:
        try:
            data = tomllib.loads(pyproject.read_text(encoding="utf-8-sig"))
        except (tomllib.TOMLDecodeError, UnicodeDecodeError):
            data = {}
        debts += _unpinned(data.get("project", {}).get("dependencies", []), "pyproject.toml")

    requirements = repo_path / "requirements.txt"
    if requirements.exists():
        debts += _unpinned(
            requirements.read_text(encoding="utf-8-sig", errors="replace").splitlines(),
            "requirements.txt",
        )

    package_json = repo_path / "package.json"
    if package_json.exists() and not any((repo_path / name).exists() for name in NODE_LOCKS):
        try:
            data = json.loads(package_json.read_text(encoding="utf-8-sig"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            data = {}
        deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
        debts += [
            DependencyDebt(name=name, constraint=str(spec), manifest="package.json")
            for name, spec in sorted(deps.items())
            if not re.fullmatch(r"\d+\.\d+\.\d+\S*", str(spec))
        ]
    return debts


def _unpinned(lines: list[str], manifest: str) -> list[DependencyDebt]:
    found = []
    for raw in lines:
        line = raw.strip()
        if not line or line.startswith(("#", "-")):
            continue
        match = _REQUIREMENT.match(line)
        if match and "==" not in match.group(2) and "@" not in match.group(2):
            found.append(
                DependencyDebt(
                    name=match.group(1),
                    constraint=match.group(2).strip() or "any",
                    manifest=manifest,
                )
            )
    return found


def dependencies_to_debt_items(deps: list[DependencyDebt]) -> list[DebtItem]:
    """Convert dependency debt to debt items."""
    return [
        DebtItem(
            id=f"dep-{i}",
            category="dependency",
            file_path=d.manifest,
            line_number=0,
            description=f"Unpinned dependency: {d.name} ({d.constraint}), no lock file entry",
            severity=d.severity,
            estimated_hours=0.5,
        )
        for i, d in enumerate(deps)
    ]
