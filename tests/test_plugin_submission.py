"""Keep Claude's source free of OpenAI agent metadata without losing it in ZIPs."""

import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "prepare_submission", ROOT / "scripts/prepare_submission.py"
)
assert SPEC is not None and SPEC.loader is not None
submission = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(submission)


def test_openai_candidate_preserves_metadata_outside_claude_source(tmp_path: Path) -> None:
    source = submission.SOURCE
    assert not list(source.rglob("agents"))
    assert not list(source.rglob("settings.json"))
    assert not list(source.rglob("commands"))
    candidate = tmp_path / "deepagentlabs"
    submission.copy_candidate(candidate)
    for skill in (source / "skills").iterdir():
        assert (candidate / "skills" / skill.name / "SKILL.md").read_bytes() == (
            skill / "SKILL.md"
        ).read_bytes()
        relative = Path("skills") / skill.name / "agents/openai.yaml"
        assert (candidate / relative).read_bytes() == (
            submission.OPENAI_METADATA / relative
        ).read_bytes()
    assert (candidate / "README.md").read_bytes() == (source / "README.md").read_bytes()
    claude = json.loads((candidate / ".claude-plugin/plugin.json").read_text())
    assert (candidate / claude["icon"]).is_file()
    assert claude["version"] == json.loads((candidate / "plugin.json").read_text())["version"]


def test_missing_openai_metadata_fails_before_copy(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    metadata = tmp_path / "metadata"
    metadata.mkdir()
    monkeypatch.setattr(submission, "OPENAI_METADATA", metadata)
    candidate = tmp_path / "candidate"
    with pytest.raises(ValueError, match="must match the source skills"):
        submission.copy_candidate(candidate)
    assert not candidate.exists()
