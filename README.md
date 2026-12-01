# Notion Building: Traceable OCR Delivery Practice

Twelve presentation packages (Home page, ten chapters, appendices A to H, a runnable demo or a paper workshop) that explain how to run a traceable, auditable OCR delivery practice: bug fixes with evidence, trustworthy evaluation, releases with a way back, and control of AI coding agents.

Start with [00_Series_Index.md](00_Series_Index.md). It has the package table, the "which pain, which package" guide, a six-session plan and the build instructions.

## What is in this repository

| Path | Content |
|---|---|
| `00_Series_Index.md` | Series index: packages, pains, session plan, how to build into Notion |
| `<package-folder>/` (12) | One package each: `Home`, chapters, appendices, `build_prompt.py`, `prompt_head_template.md`, generated `PROMPT_build_notion_pages.md`, and a `*_demo/` or workshop folder |
| `_series_kit/` | Style guide, pipeline description, lessons, anonymised case registry, `check_package.py` and its tests |

## Ground rules

- No customer data and no document values anywhere.
- No ticket ids, job ids, account ids, bucket names, host names, URLs or secrets. Cases are told by letter (`_series_kit/case_registry.md`).
- Every demo value is SIMULATION (synthetic); economic parameters are ILLUSTRATIVE.
- All pages are in English.

## Quick start

Check one package (from the repository root):

```
python3 -B _series_kit/check_package.py <package-folder>
```

Run a package demo's tests (demo folder name differs per package):

```
cd <package-folder>/<demo-folder> && python3 -B -m unittest discover -s tests
```

To build a package into Notion, paste its `PROMPT_build_notion_pages.md` into a Notion AI chat. To regenerate it after editing pages, run `python3 -B build_prompt.py` inside the package folder.

## Status

All 12 packages pass the checker with 0 FAIL and 0 WARN. Demos were run with their own tests only; they were not run against any production system. `_series_kit/work/` (drafts, backups, audits) is local only and not in this repository.
