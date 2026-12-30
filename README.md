# DSH-Unreal-Engine-Skill

> 大肥鱼 Unreal Engine 专业 AI 开发技能包

[![Tests](https://github.com/sususgh/DSH-Unreal-Engine-Skill/actions/workflows/tests.yml/badge.svg)](https://github.com/sususgh/DSH-Unreal-Engine-Skill/actions/workflows/tests.yml)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)

DSH-Unreal-Engine-Skill is an independent, automation-oriented skill for inspecting, planning, and automating Unreal Engine projects through a project-scoped Editor Python bridge. It is designed to work with Unreal Editor Python, UnrealBuildTool, AutomationTool, project C++ code, and external asset-production skills through explicit interfaces.

## Scope

- Detect Unreal Engine installations and inspect `.uproject` projects.
- Generate safe, inspectable execution plans before making changes.
- Generate a project-scoped Unreal Editor Python bridge scaffold.
- Query editor information, current-level actors, and assets through a versioned read-only request protocol.
- Coordinate asset import, levels, actors, materials, lighting, Blueprints, C++, animation, and gameplay workflows.
- Run build, automation-test, log-diagnostics, performance-review, and packaging workflows when the required local tools are available.
- Keep user approval, project boundaries, and reproducible evidence explicit.

This repository is an orchestration and tooling layer. It does **not** bundle Unreal Engine, bypass Epic's licensing, or claim that editor operations have succeeded merely because a script was generated.

## Quick start

Requires Python 3.10+.

```bash
python -m pip install -e .
dsh-unreal doctor
dsh-unreal inspect /path/to/MyGame.uproject
dsh-unreal plan --task "Create a greybox test level with a player start"
dsh-unreal bridge-init /path/to/MyGame.uproject
```

On Windows, PowerShell examples:

```powershell
py -3.11 -m pip install -e .
dsh-unreal doctor --json
dsh-unreal inspect "D:\\Projects\\MyGame\\MyGame.uproject"
dsh-unreal bridge-init "D:\\Projects\\MyGame\\MyGame.uproject"
```

The bridge scaffold is written under `Saved/DSHAutomation` inside the selected project. Open the project in Unreal Editor, enable the Python Editor Script Plugin, then run `dsh_unreal_editor_bridge.py` using the editor's Python execution facility. The example request is `request.example.json`; copy it to `request.json` before execution. The script writes `response.json`.

## Current implementation status

| Capability | Status |
|---|---|
| CLI and environment diagnostics | Initial implementation |
| `.uproject` inspection and validation | Initial implementation |
| Read-only task planning | Initial implementation |
| Project-scoped bridge scaffold | Implemented; unit tests included |
| Read-only editor protocol v1 | Implemented in script; UE runtime not yet verified |
| Automated project/level/actor creation | Planned |
| Blueprint and C++ workflows | Planned |
| Build, automation tests, profiling, packaging | Planned |
| Windows end-to-end acceptance | Not yet verified |

A detected executable is not proof that the editor is controllable. A generated script is not proof that Unreal executed it. Reports must distinguish **planned**, **started**, **completed**, and **verified** states.

## Relationship to other DSH projects

- `DSH-3D-Engine-Skill`: broader 3D engine and asset workflow orchestration.
- `DSH-Game-Development-Skill`: game-development coordinator across multiple engines.
- `DSH-Unreal-Engine-Skill`: this repository; specialist Unreal Engine implementation.

These repositories remain independently versioned. Integration happens through documented inputs and outputs, not by copying or merging their source trees.

## Safety model

- Read-only inspection is the default.
- Any operation that writes files, launches editor/build processes, changes a project, or packages a game must be explicitly requested and scoped.
- The bridge protocol v1 only allows read-only operations.
- Never overwrite project files silently.
- Never execute arbitrary generated C++/Python or editor commands without review and user authorization.
- Preserve backups or use version control before modifying user projects.
- Treat project files, plugins, scripts, and downloaded assets as untrusted input.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
```

See [SKILL.md](SKILL.md) for the agent workflow and [docs/architecture.md](docs/architecture.md) for the technical design.

## License

The repository's licensing terms will be finalized before a public release. Unreal Engine remains subject to Epic Games' own license terms; this project does not relicense Unreal Engine or third-party assets.
