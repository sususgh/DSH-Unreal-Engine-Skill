import json

import pytest

from dsh_unreal.bridge import initialize_bridge


def test_initialize_bridge_creates_project_scoped_files(tmp_path):
    project = tmp_path / "Game.uproject"
    project.write_text(json.dumps({"FileVersion": 3}), encoding="utf-8")

    result = initialize_bridge(project)

    script = tmp_path / "Saved" / "DSHAutomation" / "dsh_unreal_editor_bridge.py"
    request = tmp_path / "Saved" / "DSHAutomation" / "request.example.json"
    assert script.is_file()
    assert request.is_file()
    assert result["execution_performed"] is False
    assert result["protocol_version"] == 1
    assert "list_level_actors" in result["operations"]
    assert "ALLOWED_OPERATIONS" in script.read_text(encoding="utf-8")


def test_initialize_bridge_does_not_overwrite_existing_files(tmp_path):
    project = tmp_path / "Game.uproject"
    project.write_text("{}", encoding="utf-8")
    target = tmp_path / "Saved" / "DSHAutomation"
    target.mkdir(parents=True)
    existing = target / "dsh_unreal_editor_bridge.py"
    existing.write_text("keep-me", encoding="utf-8")

    with pytest.raises(FileExistsError):
        initialize_bridge(project)

    assert existing.read_text(encoding="utf-8") == "keep-me"


def test_initialize_bridge_requires_uproject(tmp_path):
    not_project = tmp_path / "project.json"
    not_project.write_text("{}", encoding="utf-8")

    with pytest.raises(ValueError):
        initialize_bridge(not_project)


def test_initialize_bridge_requires_existing_project(tmp_path):
    with pytest.raises(ValueError):
        initialize_bridge(tmp_path / "missing.uproject")
