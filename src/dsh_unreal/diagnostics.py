"""Read-only Unreal Engine environment and project diagnostics."""

from __future__ import annotations

import json
import os
import platform
from pathlib import Path
from typing import Any


def _candidate_engine_roots() -> list[Path]:
    candidates: list[Path] = []
    for key in ("UE_ENGINE_ROOT", "UNREAL_ENGINE_ROOT", "UE_ROOT"):
        value = os.environ.get(key)
        if value:
            candidates.append(Path(value).expanduser())

    if platform.system() == "Windows":
        candidates.extend(
            [
                Path("C:/Program Files/Epic Games/UE_5.6"),
                Path("C:/Program Files/Epic Games/UE_5.5"),
                Path("C:/Program Files/Epic Games/UE_5.4"),
                Path("C:/Program Files/Epic Games/UE_5.3"),
                Path("C:/Program Files/Epic Games/UE_5.2"),
                Path("C:/Program Files/Epic Games/UE_5.1"),
                Path("C:/Program Files/Epic Games/UE_5.0"),
                Path("C:/Program Files/Epic Games/UE_4.27"),
            ]
        )
    elif platform.system() == "Darwin":
        candidates.append(Path("/Users/Shared/Epic Games"))
    else:
        candidates.extend([Path("/opt/UnrealEngine"), Path.home() / "UnrealEngine"])

    unique: list[Path] = []
    seen: set[str] = set()
    for candidate in candidates:
        key = str(candidate).casefold()
        if key not in seen:
            seen.add(key)
            unique.append(candidate)
    return unique


def _engine_record(root: Path) -> dict[str, Any]:
    version_file = root / "Engine" / "Build" / "Build.version"
    editor_candidates = (
        root / "Engine" / "Binaries" / "Win64" / "UnrealEditor.exe",
        root / "Engine" / "Binaries" / "Linux" / "UnrealEditor",
        root / "Engine" / "Binaries" / "Mac" / "UnrealEditor.app",
    )
    record: dict[str, Any] = {
        "root": str(root),
        "exists": root.is_dir(),
        "version": None,
        "editor_executable": None,
        "editor_found": False,
    }
    if version_file.is_file():
        try:
            version = json.loads(version_file.read_text(encoding="utf-8"))
            record["version"] = ".".join(
                str(version.get(key, 0))
                for key in ("MajorVersion", "MinorVersion", "PatchVersion")
            )
        except (OSError, json.JSONDecodeError):
            record["version_error"] = "Build.version is unreadable or invalid JSON"

    for executable in editor_candidates:
        if executable.exists():
            record["editor_executable"] = str(executable)
            record["editor_found"] = True
            break
    return record


def doctor() -> dict[str, Any]:
    """Collect environment facts without launching or modifying anything."""
    engines = [_engine_record(root) for root in _candidate_engine_roots()]
    existing = [item for item in engines if item["exists"]]
    return {
        "platform": platform.platform(),
        "python": platform.python_version(),
        "environment_variables": {
            key: os.environ.get(key)
            for key in ("UE_ENGINE_ROOT", "UNREAL_ENGINE_ROOT", "UE_ROOT")
            if os.environ.get(key)
        },
        "engine_candidates": engines,
        "existing_engine_directories": len(existing),
        "editor_executables_found": sum(bool(item["editor_found"]) for item in engines),
        "note": (
            "Read-only detection only. An existing directory is not proof that the "
            "editor launches or that remote/editor automation is available."
        ),
    }


def inspect_project(project_file: str | Path) -> dict[str, Any]:
    """Validate and summarize a .uproject file without changing it."""
    path = Path(project_file).expanduser().resolve()
    result: dict[str, Any] = {
        "project_file": str(path),
        "exists": path.is_file(),
        "valid": False,
        "errors": [],
        "warnings": [],
    }
    if not path.is_file():
        result["errors"].append("Project file does not exist.")
        return result
    if path.suffix.casefold() != ".uproject":
        result["errors"].append("Expected a file with the .uproject extension.")
        return result

    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        result["errors"].append(f"Could not read valid project JSON: {exc}")
        return result

    if not isinstance(data, dict):
        result["errors"].append("Project descriptor root must be a JSON object.")
        return result

    modules = data.get("Modules", [])
    plugins = data.get("Plugins", [])
    if not isinstance(modules, list):
        result["errors"].append("'Modules' must be a JSON array.")
        modules = []
    if not isinstance(plugins, list):
        result["errors"].append("'Plugins' must be a JSON array.")
        plugins = []

    result.update(
        {
            "valid": not result["errors"],
            "project_name": path.stem,
            "project_root": str(path.parent),
            "engine_association": data.get("EngineAssociation"),
            "file_version": data.get("FileVersion"),
            "modules": modules,
            "plugins": plugins,
            "content_directory_exists": (path.parent / "Content").is_dir(),
            "config_directory_exists": (path.parent / "Config").is_dir(),
            "source_directory_exists": (path.parent / "Source").is_dir(),
        }
    )
    if not data.get("EngineAssociation"):
        result["warnings"].append(
            "EngineAssociation is absent; the engine version may need to be selected."
        )
    if not modules and not (path.parent / "Source").exists():
        result["warnings"].append(
            "No project modules or Source directory were detected; this may be a Blueprint-only project."
        )
    return result
