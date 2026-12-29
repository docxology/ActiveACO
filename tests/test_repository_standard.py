"""Repository-standard sanity tests for compliance-ActiveACO."""

import json
import re
import shlex
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_required_docs_exist() -> None:
    for rel in (
        "docs/README.md",
        "docs/repository-standard.md",
        "docs/documentation-index.md",
        "docs/verification.md",
        "docs/manuscript/config.yaml",
        "docs/manuscript/references.bib",
        "docs/api/README.md",
    ):
        assert (ROOT / rel).is_file(), rel


def test_manuscript_sections_exist() -> None:
    text = (ROOT / "docs" / "manuscript" / "config.yaml").read_text(encoding="utf-8")
    assert "files:" in text


def test_documented_contributor_commands_target_existing_suite() -> None:
    for name in ("README.md", "docs/reproduction.md", "docs/manuscript/05_reproduction_and_provenance.md"):
        markdown = (ROOT / name).read_text(encoding="utf-8").replace("\\\n", " ")
        commands = [shlex.split(line) for line in markdown.splitlines() if "-m pytest " in line]
        assert commands, name
        for command in commands:
            targets = [arg for arg in command[command.index("pytest") + 1:] if not arg.startswith("-")]
            assert targets and all((ROOT / target).exists() for target in targets), name
            assert any((ROOT / target) == ROOT / "tests" for target in targets), name


def test_current_requirements_and_retained_environment_are_distinct() -> None:
    receipt = ROOT / "evidence/2026-10-19-comparison/receipt.json"
    runtime = json.loads(receipt.read_text(encoding="utf-8"))["runtime"]
    pins = {}
    for name in ("requirements.txt", "requirements-legacy.txt"):
        for line in (ROOT / name).read_text(encoding="utf-8").splitlines():
            if line and not line.startswith(("#", "-r ")):
                package, version = line.split("==")
                pins[package] = version
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert f"NumPy {pins['numpy']}" in readme
    assert f"NumPy {runtime['packages']['numpy']}" in readme
    assert f"CPython {runtime['python']}" in readme
    assert all(pins[name] != runtime["packages"][name] for name in ("numpy", "scipy", "pandas"))


def test_manuscript_uses_reviewed_action_revisions() -> None:
    workflow_dir = ROOT / ".github/workflows"
    actions = r"(?m)^\s*-\s*uses:\s*(actions/[\w-]+)@(\S+)"
    tests = (workflow_dir / "tests.yml").read_text(encoding="utf-8")
    manuscript = (workflow_dir / "manuscript-validation.yml").read_text(encoding="utf-8")
    expected = dict(re.findall(actions, tests))
    actual = dict(re.findall(actions, manuscript))
    for name in ("actions/checkout", "actions/setup-python"):
        assert actual[name] == expected[name]
        assert re.fullmatch(r"[0-9a-f]{40}", actual[name])


def test_coverage_data_is_ignored() -> None:
    patterns = (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
    assert {".coverage", ".coverage.*"} <= set(patterns)
