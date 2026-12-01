---
title: Where things live
last_reviewed: 2026-11-20
---
# Where things live

| Artifact | Home | Owner | Checker |
|---|---|---|---|
| Deployed profile | `service_layer/profiles/` | service team | mirror check |
| Mirror of the profile | `experiment_layer/config/profiles/` | none (derived) | mirror check |
| Form config | `experiment_layer/config/forms/` | evaluation team | project copy check |
| Project copy of a form | `project_layer/projects/invoice_project/config/` | none (derived) | project copy check |
| Dataset manifest | `experiment_layer/datasets/invoice_set/manifest.json` | evaluation team | map check |
| Case folders | `project_layer/projects/invoice_project/cases/` | project leads | privacy and map checks |
| Reports | `analysis_layer/reports/` | analysis team | map check |

Rule of thumb: a derived copy is never edited. Change the owner, then
refresh the copy.
