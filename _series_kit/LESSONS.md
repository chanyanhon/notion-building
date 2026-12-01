# LESSONS: what the first six packages taught us (2026-11-27)

Context: packages 1 to 6 were built sequentially, one package at a time, with about 10 sub-agent runs each. This file records what worked, what cost time, and what to change. Read it before starting any package.

## Verdict: a converging pipeline, not a problem loop
Each package converged (research, write, demo, review, fix) and no problem repeated unfixed. But the same CLASSES of defect came back in every package, and each cost a fix pass. The fix is to move detection earlier or make it mechanical, not to work harder.

## Recurring defect classes and the control that now handles each
| # | Defect class (seen in) | Cost | Control |
|---|---|---|---|
| 1 | Fact sheets contained errors and INVENTED numbers (every package: reviewer or writer found 5 to 10 wrong claims each time) | Every writer re-verified everything | Research agent must tag each fact VERIFIED (read in code) or LEAD; writers use only VERIFIED; brief lists known discrepancies; reviewer audits the 25 key numbers |
| 2 | Cross-writer drift: case letters, timings, counts, wording differ between pages written by different agents | Rework in review | Reserved case-letter blocks per writer; Home Contents table is the timing source; case_registry.md; check_package.py |
| 3 | Demo built AFTER the pages: every demo found 2 to 6 page-vs-demo conflicts | Fix pass + re-paste of outputs | Build the demo IN PARALLEL with chapters 1 to 5 from the same brief and facts; reconcile before chapter 9 |
| 4 | Stale numbers after the demo changed (test counts 103 to 112; worked-example counts) | Fixes in 4 to 6 files | check_package.py compares test counts in pages with the real run; demo changes require re-running capture and re-pasting |
| 5 | Privacy slips: a lower-case ticket form in a path example; real service folder name; a toy hook whose bypass classes mirrored real gaps; secrets in a memory note | Risk, plus rework | check_package.py regexes (case-insensitive); reviewer security pass; class-level gaps only |
| 6 | Volatile scratch: briefs, fact sheets and the case map lived in /tmp and were wiped by a restart | Had to rebuild the kit | The kit lives in notion/_series_kit (durable); never keep working files in /tmp |
| 7 | Long chapters (demo chapters 700+ lines) and 6 takeaways instead of 5 | Style fixes | Demo chapter allowed to be long; checker flags takeaway count |
| 8 | Reviewer found real BLOCKERS every time (wrong code claims, unsourced numbers, stale statements) | Worth the cost | Keep an LLM reviewer for facts; use the script for mechanics |
| 9 | Docs in the repository disagree with the code (stale lessons, stale agent text, doc says three match types count) | Writers trusted notes | Brief carries a 'known stale docs' list; code wins; report the disagreement to the owner |
| 10 | Network or tool failure mid-run (one research run failed) | Lost a run | Re-run the stage; keep stage outputs on disk so a retry loses nothing |

## What worked well
- One brief per package with exact titles and file names: links never broke.
- Verifier habits: writers reporting 'wrong or unverifiable facts' back to the orchestrator.
- Demo repos with EXPECTED_OUTPUT captured by script and a --check gate: pasted outputs stayed truthful.
- Parity checks against the real code where safe (loading real modules read-only).
- Separate reviewer role with a strict, written checklist and exact replacement text.
- Honest-limits sections and ILLUSTRATIVE/SIMULATION labels: they removed the invention risk.
- Anonymised case letters with one registry.

## What to change (the new pipeline)
1. Durable kit, deterministic checks (check_package.py), one case registry.
2. Parallelise INSIDE a package: Writer A, Writer B and Demo builder run together; then Writer C and Writer D together; then checker, reviewer, fixer. Sequential steps drop from about 10 to 6.
3. Parallelise ACROSS packages: one chat per package using the Notion Package Builder agent; packages share only the kit (read-only except case_registry.md appends) and each owns its own folder and letter block.
4. Reserve letter blocks to prevent collisions: package 7 uses CA to CZ, package 8 DA to DZ, package 9 EA to EZ, package 10 FA to FZ (plus reuse of existing letters). Inside a package, Writer A uses the first half of the block, Writer B the second half.
5. Verify facts once, early: the research agent produces facts.md with VERIFIED/LEAD tags and a discrepancy list; the brief copies the discrepancies into ACCURACY RULES.
6. The orchestrator stays thin: it never reads whole fact sheets or pages; it reads sub-agent summaries and runs the checker.

## Honest costs
- A package costs about 10 sub-agent runs sequentially, about 6 with the new pipeline.
- Parallel packages share rate limits and the network; expect occasional failures; stage outputs on disk make retries cheap.
- Anything an LLM reviewer has to catch every time (privacy regexes, links, times, test counts) belongs in a script.
- Quality still depends on reading the repository: no pipeline removes that cost.

## Addendum: lessons from packages 7 to 10 and the two upgrades (2026-11-27)
- Parallel stages (Writer A, Writer B and the demo builder together, then Writer C and Writer D together) worked and cut the sequential steps. Letter blocks per package prevented collisions; reconciling letters between Writer A and Writer B was still the main fixer task: give both writers the same story list up front next time.
- Very long conversations make sub-agent requests time out (HTTP 408, 'timed out reading request body'): keep prompts short, point to files in the kit instead of pasting text, run at most 2 to 3 sub-agents at once, and retry one at a time.
- Upgrading an old package is mostly: anonymise, add the missing standard parts (presenter notes, takeaways, case studies, Home standard), correct stale facts, and rebuild the demo with a unittest suite, captured output and a parity check. Keep a backup of the old version in work/old_<slug>.
- A reviewer that re-derives facts from the repository (not from the fact sheet) found real errors every time; keep it.
- The checker catches mechanics (ids, links, times, takeaways, case index, demo counts, prompt freshness); it does not catch wrong claims: that stays with the reviewer.
- Never append multi-line text to a file with a shell heredoc: write a temp file with the editor tool and append it.
