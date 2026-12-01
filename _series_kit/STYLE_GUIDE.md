# Series kit: STYLE_GUIDE

Every Notion package in /Users/227205/Project/notion/<slug>/ follows this guide. The finished packages are the living reference: repo-architecture-artifact-management (best for structure), confidence-and-review-economics, extraction-pipeline-patterns, config-release-governance, observability-incident-triage, ai-agent-harness-governance (read their 00_Home.md, one chapter, one case page, A7 and build_prompt.py before writing).

## Package layout
- Folder: notion/<slug>/ with 00_Home.md, 01_... to 10_... (10 chapters; chapter 9 is the live demo or the workshop; chapter 10 is 'Minimum Version You Can Adopt Tomorrow'), A1_Appendix_A_Templates.md, A2_Appendix_B_Glossary_and_FAQ.md, A3_Appendix_C_Command_Reference.md, A4/A5 domain appendices, A6_Appendix_F_(Demo_Repo_Exercise or Workshop_Answer_Key).md, A7_Appendix_G_Common_Mistakes.md, A8_Appendix_H_(Demo_Repo_Location_and_Mapping_to_Production or Source_Map).md
- build_prompt.py + prompt_head_template.md + generated PROMPT_build_notion_pages.md (copy the mechanism from a finished package; it must exit 0)
- Demo folder <name>_demo/ (packages with a demo): README.md, EXPECTED_OUTPUT.md (captured by tools/capture_expected.py with --check), tools/, tests/ (unittest, >= 40 tests), .gitignore; stdlib Python only; deterministic seeds; no timestamps; SIMULATION label on every invented value; exit codes documented.
- Workshop packages (no demo): chapter 9 'Workshop: Paper Exercises' with data tables inside the page and an answer key appendix; no demo folder.

## Page format
- First line '# <exact title>'; second block 'Navigation: Previous: [[..]] | [[Home]] | Next: [[..]]'; then '---'; chapters have '**Time:** N minutes.' and '**Say this:** "..."'; end with 3 to 5 numbered key takeaways and a 'Related:' line and a repeated Navigation line.
- Links are [[Exact Page Title]] (H1 text without '# ').
- Home: helper quote, Owner '<your name>', Last reviewed (date, repository wins), Audience, Length, idea in one sentence, who this is for, two paths (core 30 min, extended), perspective table (director/manager, PM or BU liaison, AI engineer, QA or auditor, SRE or DevOps, new engineer), Contents table with times, ground rule, companion presentations (other packages by Home title), reading order, 'For AI assistants reading this workspace'.
- Appendices start with an 'AI reader note'. Appendix A templates, B glossary (>= 28 terms) and FAQ (>= 20), C command reference (verified commands only), D and E domain reference, F exercises or answer key, G common mistakes (>= 40 rows, tables by category), H location/mapping.
- Tables for comparisons; Mermaid (valid, simple) for 2 to 4 key diagrams; short plain sentences; no emojis; no hype; English only.
- Chapter length 80 to 200 lines (the demo chapter may be longer because it pastes real output).
- Each package has >= 3 case studies (>= 8 in the case-study chapter) using Case letters, and a 'Case index' table in the case-study chapter listing every letter used in chapters 1 to 10 with one-line story and pages.

## Privacy and anonymisation (hard rules)
- Never write: Jira ids in any form (also lower-case folder forms), PR numbers, job UUIDs, commit SHAs, cloud account ids, bucket/table/log-group names, SSO profile names, hostnames, URLs, secrets, person names, document values, real log lines. Real tool/script/folder names and option names ARE allowed when verified.
- Case letters from case_registry.md only. The private ticket-to-letter mapping is NOT stored in the kit.
- Traces, logs and data in pages and demos are synthetic and labelled SIMULATION/SYNTHETIC; economics parameters ILLUSTRATIVE.
- Describe security gaps at CLASS level; never publish bypass recipes; toy demo constructions must not mirror production patterns.
- Never print a matched secret in any tool output.

## Quality bar
- Verify every fact in the repository before writing it. Fact sheets and memory notes are leads, not proof. Unverifiable: omit or hedge ('at the time of writing', 'about').
- Never invent numbers, costs, thresholds, commands, options or script names. Label illustrative numbers. Separate repository RULES from series GUIDANCE from demo CHOICES.
- Time-sensitive counts (cases, steps, pending items): 'at the time of writing' or omit.
- Honest limits: every package says what the approach is not and when it is overkill.
