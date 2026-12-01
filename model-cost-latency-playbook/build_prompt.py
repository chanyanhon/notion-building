#!/usr/bin/env python3
"""Rebuild PROMPT_build_notion_pages.md from the page files, so the prompt never drifts from the pages.

Run it from anywhere; it works on the folder that contains this script.

- Pages are the numbered files (00_*, 01_* ...) and the appendix files (A1_*, A2_* ...), in PAGE_FILES order.
- prompt_head_template.md holds the instructions with {{PLACEHOLDERS}} for counts, the page tree, the title table
  and the list of pages that carry a Mermaid diagram.
- The script FAILS (exit 1) if a page file is missing, if a [[link]] points to a page title that does not exist,
  if the Mermaid pages differ from the ones EXPECTED_MERMAID_PAGES names, or if two pages share a title.
- The line of the Home page that starts with HOME_HELPER_PREFIX contains the placeholder "[[Page title]]" on
  purpose. It is not link-checked and is replaced by HOME_REPLACEMENT in the prompt.
- The demo folder (model_selection_demo/) is not part of the prompt: only the page files are.
- Safe to run repeatedly.
"""

import re
import sys
from pathlib import Path

PAGES_DIR = Path(__file__).resolve().parent
TEMPLATE = PAGES_DIR / "prompt_head_template.md"
PROMPT = PAGES_DIR / "PROMPT_build_notion_pages.md"

PAGE_FILES = [
    "00_Home.md",
    "01_Why_Model_Choice_Becomes_Guesswork.md",
    "02_Core_Idea_A_Model_Is_a_Role-Fit_Decision_Measured_on_Four_Axes.md",
    "03_The_Model_Roles_in_the_Pipeline.md",
    "04_How_Reasoning_Models_Are_Called_Effort_Budgets_and_Routing.md",
    "05_Evaluating_a_Model_Change.md",
    "06_Cost_and_Call_Counts.md",
    "07_Latency_Concurrency_and_the_Execution_Contract.md",
    "08_Case_Studies_Model_Changes_That_Paid_Off_Failed_or_Surprised.md",
    "09_Live_Demo_The_Model_Selection_Demo_Repo.md",
    "10_Minimum_Version_You_Can_Adopt_Tomorrow.md",
    "A1_Appendix_A_Templates.md",
    "A2_Appendix_B_Glossary_and_FAQ.md",
    "A3_Appendix_C_Command_Reference.md",
    "A4_Appendix_D_Model_Role_and_Setting_Catalogue.md",
    "A5_Appendix_E_Model_Decision_and_Gate_Rules.md",
    "A6_Appendix_F_Demo_Repo_Exercise.md",
    "A7_Appendix_G_Common_Mistakes.md",
    "A8_Appendix_H_Demo_Repo_Location_and_Mapping_to_Production.md",
]

HOME_HELPER_PREFIX = "> Paste this page as the Notion HOME page."
HOME_REPLACEMENT = "> Home page. Sub-pages are listed in the contents table below.\n"
EXPECTED_MERMAID_PAGES = "pages 2, 3, 5, 6, 7, 9 and A5"

NUMBER_WORDS = {14: "fourteen", 15: "fifteen", 16: "sixteen", 17: "seventeen", 18: "eighteen",
                19: "nineteen", 20: "twenty", 21: "twenty-one", 22: "twenty-two"}


def words(number: int) -> str:
    return NUMBER_WORDS.get(number, str(number))


def read_page(name: str) -> str:
    path = PAGES_DIR / name
    if not path.is_file():
        print(f"missing page file: {name}", file=sys.stderr)
        sys.exit(1)
    return path.read_text(encoding="utf-8").rstrip("\n") + "\n"


def page_label(name: str) -> str:
    prefix = name.split("_")[0]
    if prefix == "00":
        return "Home"
    return prefix if prefix.startswith("A") else str(int(prefix))


def join_pages(labels: list[str]) -> str:
    return ", ".join(labels[:-1]) + " and " + labels[-1] if len(labels) > 1 else labels[0]


pages = {name: read_page(name) for name in PAGE_FILES}
titles = {name: body.splitlines()[0].removeprefix("# ").strip() for name, body in pages.items()}
home_title = titles[PAGE_FILES[0]]
total = len(PAGE_FILES)
children = total - 1
appendices = sum(1 for name in PAGE_FILES if name.startswith("A"))
numbered = total - 1 - appendices

# --- integrity checks -------------------------------------------------------------------------------------------
known = set(titles.values()) | {"Home"}
problems = []
for name, body in pages.items():
    checked = "".join(line for line in body.splitlines(keepends=True) if not line.startswith(HOME_HELPER_PREFIX))
    for target in re.findall(r"\[\[(.+?)\]\]", checked):
        if target not in known:
            problems.append(f"{name}: link to unknown page [[{target}]]")
mermaid_pages = [page_label(n) for n, b in pages.items() if "```mermaid" in b]
mermaid_text = f"pages {join_pages(mermaid_pages)}"
if mermaid_text != EXPECTED_MERMAID_PAGES:
    problems.append(f"Mermaid blocks are on {mermaid_text}, the script expects {EXPECTED_MERMAID_PAGES}")
if len(set(titles.values())) != total:
    problems.append("duplicate page titles")
if problems:
    print("\n".join(problems), file=sys.stderr)
    sys.exit(1)

# --- build --------------------------------------------------------------------------------------------------------
tree = "\n".join([f"Home: {home_title}"] + [f"  {titles[n]}" for n in PAGE_FILES[1:]])
table = "\n".join(["| Page | Exact Notion title |", "|---|---|"] + [f"| {page_label(n)} | {titles[n]} |" for n in PAGE_FILES])
head = TEMPLATE.read_text(encoding="utf-8")
for key, value in {"TOTAL": str(total), "NUMBERED": str(numbered), "APPENDICES": str(appendices),
                   "CHILDREN": str(children), "CHILDREN_WORDS": words(children), "TOTAL_WORDS": words(total),
                   "TREE": tree, "TITLE_TABLE": table, "MERMAID_PAGES": EXPECTED_MERMAID_PAGES}.items():
    head = head.replace("{{" + key + "}}", value)
assert "{{" not in head, "unreplaced placeholder in the template"

blocks = []
for index, name in enumerate(PAGE_FILES):
    body = pages[name]
    if index == 0:
        lines = body.splitlines(keepends=True)
        helper = [i for i, line in enumerate(lines) if line.startswith(HOME_HELPER_PREFIX)]
        assert len(helper) == 1, "home helper line not found exactly once"
        lines[helper[0]] = HOME_REPLACEMENT
        body = "".join(lines)
    start = f"<<<PAGE {index} START" + (": HOME>>>" if index == 0 else ">>>")
    blocks.append(f"{start}\nNotion title: {titles[name]}\n\n{body}<<<PAGE {index} END>>>\n")

footer = f"""# FINAL REMINDER

- Create all {total} pages before writing content, so every link target exists.
- Convert every `[[Title]]` to a real page link (or `@Title` in Situation B). Zero literal `[[` or `]]` may remain.
- Mermaid blocks on {EXPECTED_MERMAID_PAGES} must be set to the Mermaid language.
- Do not add, remove or reword content. Do not make anything public.
- Finish with the REPORTING section, honestly.

=== END OF PROMPT ===
"""

out = (head.rstrip("\n") + "\n\n# THE PAGE TEXT\n\nEverything between the markers below is the exact text to use. "
       "Markers themselves are NOT part of the page text.\n\n" + "\n".join(blocks) + "\n" + footer)
PROMPT.write_text(out, encoding="utf-8")
print(len(out), "characters;", total, "pages;", sum(b.count("[[") for b in pages.values()), "links checked")
