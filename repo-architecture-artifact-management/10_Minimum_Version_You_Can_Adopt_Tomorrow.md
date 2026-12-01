# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Live Demo: The Artifact Map Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need our scripts to start. You need seven rules, one table and one hour. Add tooling only when a rule is broken twice."

## Seven rules that need no tooling

1. **Every artifact has one owner, one home and one checker.** If you cannot name the three for a file, that file is the first problem.
2. **A copy is allowed only with a command that overwrites it and a command that compares it.** Never edit a copy by hand; change the original and re-sync.
3. **Real data and secrets are ignored; templates and examples are tracked.** Ignore the contents of a folder (`folder/*`) and re-include its README and templates.
4. **Tracked files hold counts, hashes, field names and IDs, never values.** Values live in one approved place that is not git.
5. **One branch in your own repository, one worktree per task in someone else's.** Commit at milestones, tag before anything destructive, never rewrite history, never stash where private files exist.
6. **Ask before any step you cannot undo:** push, pull request, deploy, delete, a message to other people.
7. **Every session ends the same way:** update the handoff, update the map if a folder changed, run the checks, commit with a message that says what and why.

## One-hour setup for your own repository

| Minutes | Step | Result |
|---|---|---|
| 10 | **Owner table.** List your top-level folders: purpose, owner, tracked or local, what the folder never does. Keep it in one file (we use a JSON map) | You can answer "where does this live and who decides" |
| 10 | **Ignore pattern.** For each folder with real data or secrets, add `folder/*` and re-include `folder/README.md` and `folder/_templates/`. Test with `git check-ignore -v <path>` and `git add -n .` | Private by layout; structure stays visible |
| 15 | **Mirror and compare script.** Pick your most duplicated file set (configuration is usually it). Write two commands: one that copies original to copy, one that compares hashes and prints the differences. Exit code 1 on a difference | Drift is loud |
| 10 | **Map file and checker.** A small script that fails when a listed folder is missing, an unlisted folder exists, or the map's last-verified date is older than your limit (we use 30 days) | The map cannot rot silently |
| 10 | **Pre-commit hook.** Run the map checker, the docs freshness check and the case or record validator. Add an installer script that copies the hook into the git hooks folder; run it once per clone | Bad commits are blocked at the door |
| 5 | **Session-end checklist.** Write rule 7 as a short checklist file next to your docs and close every session with it | Handoffs and checks happen every time |

Use only the standard library and a shell.

## What to put in the first versions

| Piece | Smallest useful content |
|---|---|
| Map entry | `path`, `owner`, `status`, `git` (tracked, ignored or mixed), `last_verified` |
| Mirror compare | Walk both folders, hash every file, list missing, extra and changed |
| Docs freshness | Every page has a `last_reviewed` date; fail when older than your limit |
| Hook | Run the three checks; fail if any fails; print where to read more |
| Handoff note | What was done, what is open, what to check first |

Templates for all of these are in [[Appendix A: Templates]], and the demo repository in [[9. Live Demo: The Artifact Map Demo Repo]] shows working versions you can read in a few minutes.

## What NOT to copy yet

| Do not copy yet | Why |
|---|---|
| The full set of AI agents with hooks and model pinning | They solve our audited workflows. Start with the shared rules file and a read-only guide |
| Phase checklists with a machine-checked case file | Valuable only after you have repeated the same ticket workflow many times |
| Frozen dataset ledgers with parent chains | Needed when ground truth changes and runs must be reproducible; start with versioned folders and hashes |
| Per-project copy pairs and registries | Copy one pair first; extra scope means extra checkers to maintain |
| A worktree helper script | Do it by hand (`git worktree add`) for a month; script it when you repeat it |
| History rewriting or bundles | Only needed if sensitive data was ever tracked; prevention is cheaper |
| Long documentation sets | A short map and a short rules file beat a long guide nobody re-reads |

## A worked first day

| Moment | Action |
|---|---|
| Morning | Write the owner table for your top-level folders; mark which hold real data |
| Before lunch | Add the ignore patterns and a tracked README or template in each of those folders |
| Afternoon | Choose one duplicated configuration set; write the overwrite and compare commands; run the compare and read the first drift report |
| End of day | Install the hook, write the session-end checklist, make the first commit that says what and why, and tag it |

## What to expect

- The first week you will find files with no owner. That is the point.
- The first drift report will be longer than you like. Fix the originals, re-sync the copies, and keep the checker.
- Do not hide a failing check by editing the checker or bumping a date without reading the page.
- Ignored folders have no backup. Decide where a separate copy of your local-only records lives before you need it.

## What this approach is not

- It is not a security control. The hooks and checkers catch mistakes and drift; they do not stop a determined person. An agent hook is a guard rail inside a tool, not a firewall.
- It is partly enforced and partly habit. The map, docs and case checks run on every commit; the mirror test, the copy-drift check and the test suites run only when someone runs the health checks. Rules about not publishing values rely on people and on the pre-publish scan.
- It is not a backup. Ignored folders are outside git history. Plan their backup separately.
- It is not versioned in these slides. The Notion pages are a snapshot; the repository files win when they disagree.

## When this approach is overkill

| Situation | Do instead |
|---|---|
| One person, one repository, no customer data | The ignore pattern, a short README and a session-end habit are enough |
| Throw-away prototype | Skip the map and the hook; add them when a second person joins |
| No copied config anywhere | You do not need the mirror chain; keep the owner table |
| A team that already has CI with required checks | Run the same checks in CI instead of a local hook |

The adoption cost is real: the map and the docs freshness rule add a small recurring maintenance load. Pay it where a wrong or stale file has caused a real incident.

## Key takeaways

1. Seven rules cost nothing: one owner, copies with commands, ignore data and track templates, no values in git, careful git habits, ask before irreversible steps, end every session the same way.
2. One hour is enough for an owner table, an ignore pattern, a mirror compare, a map check, a hook and a session-end checklist.
3. Add tooling when a rule is broken twice, not before.
4. Do not copy the agents, the ledgers or the helper scripts on day one.
5. Name your local-only records and where their backup lives on day one.

---

Related: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] | [[5. One Source of Truth and Drift Checks]] | [[Appendix A: Templates]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[9. Live Demo: The Artifact Map Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]
