# Architecture

## Current layers

- **Skill contract** — `SKILL.md` defines agent behavior, authorization boundaries, and evidence requirements.
- **CLI** — stable user-facing entry point for diagnostics, project inspection, and planning.
- **Diagnostics** — read-only discovery of engine candidates and project descriptor metadata.
- **Planner** — deterministic planning output; it never executes the plan.
- **Tests/CI** — validates the Python orchestration layer independently of Unreal Editor.

## Planned Unreal integration

1. **Editor bridge**: a project-scoped Unreal Editor Python entry point and a local controller protocol.
2. **Project operations**: create/open project, create levels and actors, import assets, configure materials and lighting.
3. **Gameplay authoring**: Blueprint and C++ scaffolding with compile and validation feedback.
4. **QA**: Editor automation tests, functional tests, log collection, screenshots, and reproducible reports.
5. **Delivery**: UnrealBuildTool/AutomationTool orchestration, platform packaging, artifact manifests.

## Bridge design requirements

- Bind every request to an explicit project root and engine installation.
- Use a versioned JSON request/response envelope.
- Support dry-run and operation allowlists.
- Require explicit approval for writes, process launch, deletion, build, and packaging.
- Use bounded timeouts and capture stdout/stderr/log paths.
- Do not expose an unauthenticated network listener. Prefer a local-only named pipe or loopback endpoint with an authorization token.
- Make operations idempotent where possible and return structured status: planned, started, completed, failed, or verified.

## Validation boundary

Unit tests can verify path validation, request schemas, planning, and orchestration. Only a real Unreal Editor installation can verify editor APIs, asset creation, Blueprint compilation, C++ builds, automation tests, and packaged game behavior.
