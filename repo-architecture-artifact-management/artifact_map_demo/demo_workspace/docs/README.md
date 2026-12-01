---
title: Demo workspace guide
last_reviewed: 2026-11-20
---
# Demo workspace guide

Start here. The workspace has four boxes and a docs folder.

| Box | Folder | Tracked in git |
|---|---|---|
| Service layer | `service_layer/` | yes |
| Experiment layer | `experiment_layer/` | config and manifests; dataset contents are local |
| Project layer | `project_layer/` | config copies and templates; cases and knowledge are local |
| Analysis layer | `analysis_layer/` | README only; reports are local |

Pages:

- `docs/guide/where_things_live.md`: which box owns which artifact.
- `docs/guide/change_a_profile.md`: the one safe way to change a profile.
- `docs/guide/session_end_checklist.md`: what to run before you stop.
- `docs/troubleshooting.md`: what a failing check means.

The folder list and owners are registered in `.workspace-map.json`.
