---
title: Troubleshooting
last_reviewed: 2026-11-20
---
# Troubleshooting

| Message | Meaning | Fix |
|---|---|---|
| `[CHANGED]` from the mirror check | A mirror file differs from the original | Change the original, then refresh the mirror |
| `[DRIFT]` from the project copy check | A copy differs from its owner | Change the owner, then refresh the copy |
| `[MAP]` unregistered folder | A top-level folder has no owner | Register it in `.workspace-map.json` |
| `[PRIVACY]` | A tracked file holds an id or value | Remove it; keep it in `project_layer/projects/invoice_project/cases/` |
| `[DOCS]` stale | A page was not reviewed for 30 days | Re-read it and update last_reviewed |
