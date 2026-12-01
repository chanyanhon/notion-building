# PIPELINE: roles and prompts for building a package (v2, parallel)

Kit folder: /Users/227205/Project/notion/_series_kit/ (STYLE_GUIDE.md, LESSONS.md, case_registry.md, check_package.py, this file). Work files for a package go to /Users/227205/Project/notion/_series_kit/work/<slug>/ (facts.md, brief.md, cases_A.md, cases_B.md), never /tmp.
Finished packages to imitate: repo-architecture-artifact-management, confidence-and-review-economics, extraction-pipeline-patterns, config-release-governance, observability-incident-triage, ai-agent-harness-governance (under /Users/227205/Project/notion/).

## Universal hard rules (every role)
- Write only inside your package folder or the kit work folder. Never edit other workspace files. No state-changing git commands. Use python3 -B and remove __pycache__ you create.
- NEVER write customer data, document values, job ids, Jira ids in any form (grep -iE 'jac-?[0-9]|vap-?[0-9]|jcl-?[0-9]' including lower-case folder forms), PR numbers, SHAs, cloud account ids, bucket/table/log-group names, SSO profile names, hostnames, URLs, secrets, person names. Case letters only.
- Verify every repository fact before writing (read the real file/script/argparse). Facts from fact sheets or memory notes are leads. Unverifiable: omit or hedge. NEVER invent numbers, thresholds, costs, commands, options. Illustrative numbers are labelled ILLUSTRATIVE; demo values SIMULATION.
- Chapters: exact H1 title from the brief; Navigation line; **Time:** and **Say this:**; substantive content with concrete anonymised examples; tables; 3 to 5 numbered takeaways; Related line; 80 to 200 lines (demo chapter may be longer).
- Self-review: run `python3 -B /Users/227205/Project/notion/_series_kit/check_package.py <package folder>` and fix what is yours.

## Roles
- Researcher: write work/<slug>/facts.md (<= 600 lines): each fact with source path and tag VERIFIED (read in code/config) or LEAD; a 'Discrepancies' list (docs vs code); case stories (generic); gaps; candidate demo design; analogies. No private data.
- Brief author (orchestrator): write work/<slug>/brief.md from the topic seed: exact titles and file names, ACCURACY RULES (including the discrepancy list), content plan per page, demo or workshop requirements, letter block and its split between Writer A and Writer B.
- Writer A: 00_Home.md and chapters 01 to 05. Writer B: chapters 06 to 08 and 10 (not 09). They run IN PARALLEL: they must not depend on each other's text; Home's Contents table (written by A, titles fixed by the brief) fixes the times; B reads Home when it exists, else follows the times in the brief. Cases: A uses the first half of the letter block, B the second half; each records letters in work/<slug>/cases_A.md or cases_B.md. Chapter 08's Case index (B) must list every letter used on pages 01 to 10 after both are done: the Fixer reconciles.
- Demo builder (packages with a demo): runs IN PARALLEL with A and B from the brief and facts; builds <name>_demo/ per STYLE_GUIDE; mirrors real semantics read from code; tests >= 40; capture_expected.py with --check; optional check_parity.py (read-only import of real modules). Lists any page-vs-demo conflict it can foresee.
- Writer C: chapter 09 (live demo with REAL pasted output re-run, or the workshop chapter), A3 command reference (verified), A6, A8. Runs after A, B and Demo exist. In parallel with Writer D.
- Writer D: A1, A2, A4, A5, A7, then build_prompt.py + prompt_head_template.md adapted from a finished package; `python3 -B build_prompt.py` must exit 0.
- Checker: run check_package.py; Fixer fixes every FAIL (and WARN where sensible).
- Reviewer (read-only): numbers audit (25 most important claims traced), code-claim verification, security pass (class-level gaps only; no bypass recipes; toy constructions do not mirror production), case index vs usage, consistency, balance for director, PM, engineer, QA, auditor, newcomer. Report BLOCKERS / SHOULD FIX / NICE TO HAVE with file:line and exact replacement text, under 90 lines.
- Fixer: applies reviewer items exactly, verifies each claim in the repo first, reruns build_prompt.py, capture_expected --check and tests; reports what was declined and why.

## Stage order (v2)
S0 setup -> S1 research -> S2 brief -> S3 [Writer A || Writer B || Demo builder] -> S4 [Writer C || Writer D] -> S5 check_package.py + Fixer -> S6 Reviewer -> S7 Fixer -> S8 final check_package.py, register new letters in case_registry.md, report.
