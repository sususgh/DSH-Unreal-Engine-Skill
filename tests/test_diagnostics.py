import json

from dsh_unreal.diagnostics import inspect_project


def test_inspect_valid_blueprint_project(tmp_path):
    project = tmp_path / "Demo.uproject"
    project.write_text(
        json.dumps({"FileVersion": 3, "EngineAssociation": "5.4", "Modules": [], "Plugins": []}),
        encoding="utf-8",
    )

    result = inspect_project(project)

    assert result["valid"] is True
    assert result["project_name"] == "Demo"
    assert result["engine_association"] == "5.4"
    assert result["source_directory_exists"] is False


def test_inspect_missing_project(tmp_path):
    result = inspect_project(tmp_path / "Missing.uproject")

    assert result["valid"] is False
    assert "Project file does not exist." in result["errors"]


def test_inspect_invalid_json(tmp_path):
    project = tmp_path / "Broken.uproject"
    project.write_text("{not-json", encoding="utf-8")

    result = inspect_project(project)

    assert result["valid"] is False
    assert result["errors"]


def test_inspect_wrong_extension(tmp_path):
    project = tmp_path / "project.json"
    project.write_text("{}", encoding="utf-8")

    result = inspect_project(project)

    assert result["valid"] is False
    assert "Expected a file with the .uproject extension." in result["errors"]
