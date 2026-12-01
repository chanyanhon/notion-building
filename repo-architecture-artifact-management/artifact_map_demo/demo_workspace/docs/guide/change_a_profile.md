---
title: Change a profile
last_reviewed: 2026-11-20
---
# Change a profile

1. Edit the original: `service_layer/profiles/invoice_profile.json`. Get it
   reviewed like any service change.
2. Refresh the mirror in `experiment_layer/config/profiles/` with the mirror
   check in write mode. Never edit the mirror by hand.
3. Run the health checks. A hand-edited mirror shows up as CHANGED.
4. Commit with a message that says what changed and why.
