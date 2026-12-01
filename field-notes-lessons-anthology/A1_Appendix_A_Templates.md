# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a user asks to write down a lesson as a control, to plan the adoption of lessons in a team, to review an incident or a retro in the series format, or to keep a register of controls with their layers and review dates. Fill every `<placeholder>`. Never invent a value. Tags: `[GUIDANCE]` is advice of this series that a team may change, `[ILLUSTRATIVE]` is an invented example that shows how a field is filled and is never evidence, `[MEASURED]` is a count that a script or a tool printed (copy it with the command), `[HYPOTHESIS]` is a statement not yet verified, with the check that would settle it. All four templates are guidance of this series: the repository has its own case, handoff and release templates, and these are built to sit beside them, not to replace them. Never put document values, ticket or job identifiers, pull request numbers, commit hashes, account identifiers, bucket, table or log-group names, host names, URLs, secrets or person names into a filled template that leaves your machine. Counts, hashes of files, field names, case letters and role names are fine.

---

## How to use the templates

| # | Template | Use it when | Related page |
|---|---|---|---|
| 1 | Lesson record | A failure taught something and you want it to become a control someone owns | [[1. How to Use This Anthology]], [[2. Core Idea: A Lesson Is a Control You Can Adopt]] |
| 2 | Adoption plan | A team wants to adopt three to five lessons in order, with owners and a review date | [[10. Minimum Version You Can Adopt Tomorrow]], [[9. Workshop: Decision Checklists in Practice]] |
| 3 | Retro or incident review | An incident, a surprise or a finished ticket should leave a lesson, not only a story | [[8. Cross-Package Themes, Tensions and Case Index]] |
| 4 | Control register | You want one table that says which rule is enforced by what, and which is only advice | [[Appendix D: Lesson Catalogue]] |

Order of use: write a lesson record (1) when the failure is fresh, put its control into the register (4), bundle several records into an adoption plan (2) for the team, and run a retro review (3) after each incident or finished ticket so that the next lesson record starts from a short, evidence-based story.

Tag rule for every template: the evidence line names a package and a page (plain text, as on page 1), or a case letter, or "none: advice only". A lesson with no evidence is a suggestion, and the template says so.

## 1. Lesson record

One per lesson. It is the card format of pages 3 to 7 turned into a form. `[GUIDANCE]`

```markdown
# Lesson record: <short title>

Id: <your id, for example T-01>          Written on: <date>          Owner: <role>
Perspective (main first): D | P | E | Q | S | A | N     Source: <failure, review or a package page>

## The five fields
- Lesson (one sentence, plain words): <what to remember>
- Why (one or two sentences, tied to a recorded failure): <what goes wrong if we ignore it>
- Control (name the layer: habit | template | script | hook | review): <what we do, and who owns it>
- Evidence (package and page, or a case letter, or "none: advice only"): <pointer>
- Perspective: <codes>

## Fit check
- Would this control have stopped the failure the day it happened? yes | no | partly: <why>
- Does it work only when someone remembers? yes | no.  If yes: it is a habit, write down who owns it
- What does the control not see? <the class of case it misses>
- Cheapest layer that can enforce it (page 2, questions 1 to 5): <layer>.  Chosen layer: <layer>.  Same? yes | no: <why not>

## Status
- Enforced by: <script, hook, review step> | advice only
- First run on a real change: <date> and what it caught or missed: <counts, no values>
- Review date: <date>     Decision at review: keep | tighten | automate | drop
```

Example `[ILLUSTRATIVE]`:

```markdown
# Lesson record: a regression pack that scores nothing

Id: T-01          Written on: <date>          Owner: <QA owner role>
Perspective: Q (main); A, E     Source: Case C, told on page 6 of this anthology
- Lesson: After a promotion, the number of scored cells must equal the number of confirmed cells.
- Why: A pack that scored zero fields passed on the broken build and on the fix.
- Control (script, habit): the promotion step refuses a confirmed field that the policy skips; the reviewer reads the scored count.
- Evidence: Package "Trustworthy Evaluation", page "9. Minimum Version You Can Adopt Tomorrow", rule 7; Case C
- Fit check: would it have stopped it? yes. Misses: a pack that scores the wrong fields.
- Enforced by: script (partly); review date: <date>
```

Notes:
- The five fields are the same on every card; keep them short so the record fits on one screen.
- "Advice only" is a valid status. The harness package says an auditor can work with an honest label, and cannot check a claim of full enforcement (AI Agent Harness Governance p2, takeaway 5).
- A record without a "what the control misses" line is not finished: every layer has a "cannot enforce" column (page 2).

## 2. Adoption plan

For a team that adopts three to five lessons. One page. `[GUIDANCE]`

```markdown
# Adoption plan: <team or area>

Prepared by: <role>     Date: <date>     Review date: <date, one month later>
Lessons chosen (ids of Appendix D or your own): <L__, L__, L__>
Why these: <the failure each one answers; case letters or "seen in our own work">

| # | Lesson | Control and layer | Owner (role) | Where it lives | First use on | Done when |
|---|---|---|---|---|---|---|
| 1 | <lesson> | <control> (<habit, template, script, hook, review>) | <role> | <file, template, checklist, review step> | <real change> | <observable condition> |
| 2 | | | | | | |
| 3 | | | | | | |

## Order and dependencies
- Start with the cheapest layer; move up only when a rule has been broken twice (page 2): <which>
- Dependency: <lesson A must exist before lesson B because ...>

## What we will not do yet
- <lessons deliberately left out and why, for example "no hook until the procedure is stable">

## Honest limits
- Enforced: <list>.  Advice only: <list>.
- Not verified: <what we did not check>

## Review (fill on the review date)
| # | Kept, tightened, automated or dropped | What it caught | What it missed | Next step |
|---|---|---|---|---|
| 1 | | <count> | <class of case> | |
```

Notes:
- The five-step adoption of page 1 is the procedure: pick, choose the layer, name the owner and place, run once, review in a month.
- Choose the first lesson from your own chapter: the one whose failure you have seen. Do not adopt lessons for failures nobody on the team has had (page 10: "overkill" table).
- Time estimates in a plan are your own guesses; label them ILLUSTRATIVE.

## 3. Retro or incident review

Use after an incident, a surprise or a finished ticket. Told by letter; no values and no identifiers. `[GUIDANCE]`

```markdown
# Review: <case label or letter>, <area>

Date: <date>     Facilitator: <role>     Environment(s): <dev | uat | prod | none>
Facts (counts, names, hashes only; no document values, no job or ticket identifiers):
- What was reported or planned: <one sentence>
- What the evidence showed: <trace, original with hash, config snapshot, stored result: which were collected>
- What was decided and by whom: <decision, role of the decider, "default" if nobody decided>

## Timeline (no values)
| Step | What happened | Evidence | Gap (missing owner, home, checker, record or step) |
|---|---|---|---|
| 1 | <step> | <artifact name> | <gap or "none"> |

## Questions (answer each with yes, no or "not checked")
1. Did we know who owns the artifact, where it lives and what checks it? (lesson L01)
2. Did a number carry its identity, or was it "unverified"? (L28)
3. Did we reproduce from the stored original before choosing a lever? (L15, L10)
4. Was every other document checked, and each regression named? (L23)
5. Did we check what actually ran: served model, builds, parameter in the log? (L37, L48)
6. Did a pass score anything: scored cells equal confirmed cells? (L30)
7. Did anyone say more than the evidence proves? DEV, UAT and PROD separate? (L13, L16)
8. Which decision belonged to the owner, and was it recorded with a decider? (L12)
9. Was a note or an older page trusted over the code? (L18)
10. Did a value, a key or an identifier leave its folder? (L02, L40)

## Lessons
| Lesson (one sentence) | Control (layer) | Owner | Evidence (case letter or page) | Record id |
|---|---|---|---|---|
| <lesson> | <control> | <role> | <pointer> | <T-__> |

## Cause
- Bucket and its evidence, or "not identified" with the list of what was checked: <text>
- Not identified is an acceptable entry; "flaky", "model drift" or "not our fault" are not, without proof (L16).

## Open items
- <what is missing, who owns it, by when>
```

Notes:
- The ten questions are the lessons that recur most often in the case chapters; do not treat them as a complete audit.
- Use one letter per story. If your own organisation keeps a case list, keep the private mapping from letter to ticket out of tracked files (Home, ground rule).
- A review is not an approval of anything. It records what happened and which control would have caught it.

## 4. Control register

One table for the whole team, kept next to the case record or the policy file. It is the template that page 10 starts with. `[GUIDANCE]`

```markdown
# Control register: <team or area>

Owner: <role>     Last reviewed: <date>     Next review: <date>

| # | Lesson | Control | Layer | Enforced by | Cannot see (class of miss) | Owner | Review date | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | <lesson> | <what we do> | habit | person | <miss> | <role> | <date> | advice |
| 2 | <lesson> | <what we do> | template | form with a blank | <miss> | <role> | <date> | advice |
| 3 | <lesson> | <what we do> | script | <script name> | <what it does not read> | <role> | <date> | enforced for <scope> |
| 4 | <lesson> | <what we do> | hook | <hook name> | <spellings or tools it misses> | <role> | <date> | enforced, fails open |
| 5 | <lesson> | <what we do> | review | <reviewer role> | <what they are not shown> | <role> | <date> | enforced by a person |

## Legend
- Layers: habit, template, script, hook, review (page 2). Status values: enforced (say for which scope), advice, retired.
- "Cannot see" is mandatory. Every control misses something; a row that leaves it blank is a claim of completeness.

## Review log
| Date | Row | Kept, tightened, automated or dropped | Reason (counts, no values) |
|---|---|---|---|
```

Example rows `[ILLUSTRATIVE]` (entries, not recorded results):

| Lesson | Control | Layer | Enforced by | Cannot see | Status |
|---|---|---|---|---|---|
| A number needs an identity (L28) | Run record with the identity line beside each figure | template | form with a blank | That the identity is true | advice |
| Three answers before a push (L05) | One-page push note | template | the person who runs the write | That the backup is good | advice |
| No keys in tracked config (L40) | Environment variables, an example file, a rotation checklist | habit, review | reviewer | A key in a note or in history | advice (manual scan) |
| Copies equal originals (L41) | Mirror check after each merge | script | the check script | Pairs the script does not compare | enforced for the compared pairs |

Notes:
- The "Status" column is where honesty lives. The agent harness package lists only a handful of controls enforced by something other than text or a label (AI Agent Harness Governance A4, takeaway 1); your register will look similar.
- Review each row after a month: keep, tighten, automate or drop; write the decision in the log.
- The register is not a compliance claim. It says what you do and what it misses.

## Key takeaways

1. A lesson record has five fields and a fit check; "advice only" is an allowed status and "what it misses" is mandatory.
2. An adoption plan picks three to five lessons, one owner each, and a review date one month later.
3. A retro review is told by letter, without values or identifiers, and ends with lessons that become records.
4. The control register is one table with layer, enforced-by, cannot-see, owner and review date.
5. These templates are guidance of this series; they do not replace the repository's own case and release templates.

---

Related: [[1. How to Use This Anthology]] | [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[10. Minimum Version You Can Adopt Tomorrow]] | [[Appendix B: Glossary and FAQ]] | [[Appendix D: Lesson Catalogue]]

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]
