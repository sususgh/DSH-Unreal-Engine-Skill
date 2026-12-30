# Architecture

## Current layers

- **Skill contract** — `SKILL.md` defines agent behavior, authorization boundaries, and evidence requirements.
- **CLI** — diagnostics, project inspection, planning, and bridge scaffolding.
- **Diagnostics** — read-only discovery of engine candidates and project descriptor metadata.
- **Planner** — deterministic planning output; it never executes the plan.
- **Bridge generator** — writes a project-scoped Editor Python script and sample request without overwriting existing files.
- **Editor bridge protocol v1** — JSON request/response protocol with a strict read-only operation allowlist.
- **Tests/CI** — validates the Python orchestration layer independently of Unreal Editor.

## Bridge protocol v1

Request envelope:

```json
{
  "protocol_version": 1,
  "request_id": "unique-request-id",
  "operation": "get_editor_info",
  "params": {}
}
```

Supported operations:
- `ping`
- `get_editor_info`
- `list_level_actors`
- `list_assets` (root path restricted to `/Game`)

Response envelope includes `protocol_version`, `request_id`, `status`, `result`, and `error`.

The generated script reads `Saved/DSHAutomation/request.json` (or `DSH_UNREAL_REQUEST_FILE`) and writes `Saved/DSHAutomation/response.json`. It must be run inside the Unreal Editor Python environment with the Python Editor Script Plugin enabled.

## Security and scope

- Every scaffold is generated inside the explicitly selected project's `Saved/DSHAutomation` directory.
- Existing scaffold files are never overwritten by `bridge-init`.
- Protocol v1 is read-only and has no arbitrary Python execution operation.
- No network listener or unauthenticated remote endpoint is created.
- Future write operations require a separately reviewed protocol version, explicit user authorization, path validation, dry-run support, and audit logs.

## Planned integration

1. Add a local controller that safely writes requests, waits for responses, validates request IDs, and enforces timeouts.
2. Add controlled editor operations for creating levels, actors, materials, and importing assets.
3. Add Blueprint/C++ scaffolding and compile feedback.
4. Add Editor automation tests, functional tests, log collection, screenshots, and reproducible reports.
5. Add UnrealBuildTool/AutomationTool orchestration, profiling, platform packaging, and artifact manifests.

## Validation boundary

Unit tests can verify path validation, scaffold generation, protocol envelopes, and orchestration. Only a real Unreal Editor installation can verify editor APIs, asset queries, actor enumeration, Blueprint compilation, C++ builds, automation tests, and packaged game behavior.
