# 9. Workshop: Decision Checklists in Practice

Navigation: Previous: [[8. Cross-Package Themes, Tensions and Case Index]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 20 minutes.
**Say this:** "You have read forty lessons. Now use them on paper. Five short exercises, all on invented data: pick the controls for a symptom, run a checklist on a change, name the lesson an incident broke, plan how your team adopts three lessons, and settle two pieces of advice that seem to disagree. Nothing runs, nothing is production, and the answers are not on this page: they are in Appendix F. Work in pairs, write your answer before you look."

## How this workshop works

- Everything on this page is SIMULATION: the forms, counts, page fractions and notes are invented. Do not replace them with real documents, values, ticket or job identifiers.
- The times are ILLUSTRATIVE planning estimates for a pair that has read pages 2 to 8; they are not measurements.
- Materials for all exercises: the lesson cards L01 to L40 (chapters 3 to 7, the "at a glance" tables), the five layers of [[2. Core Idea: A Lesson Is a Control You Can Adopt]], the seven checklists of [[Appendix E: Decision Checklists]], and the templates of [[Appendix A: Templates]].
- Answers, with reasoning and pointers to the packages, are in [[Appendix F: Workshop Exercise Answer Key]]. Do not open it until the pair has written its answers.

| Exercise | Skill | Estimate | Core path |
|---|---|---|---|
| 1. Pick the controls for a symptom | Match a symptom to a lesson and the cheapest layer | 5 min | yes: this is the 5-minute slot |
| 2. Run a checklist on a change | Use a decision checklist and reach go or no-go | 4 min | no |
| 3. Spot the violated lesson | Recognise a lesson in a messy incident note | 4 min | no |
| 4. Plan to adopt three lessons | Choose, size and own controls with a small budget | 4 min | no |
| 5. Resolve a tension | Read two pieces of advice by symptom, not by slogan | 3 min | no |

## Exercise 1: Pick the controls for a symptom

- **Goal:** go from what you see to the lesson that explains it and the cheapest control that stops it.
- **Materials:** the symptom table below; the "at a glance" tables of chapters 3 to 7; the layers on page 2.
- **Steps:** (1) For each symptom write the lesson id that applies. (2) Choose the cheapest layer that could enforce the control (habit, template, script, hook or review). (3) Write one thing that control would not catch.
- **Time:** 5 minutes, about one minute per symptom (ILLUSTRATIVE).
- **Think about:** which symptoms point to a lesson you had not expected, and which two symptoms could share one control.

SIMULATION data: five symptoms from an invented team.

| # | What the team observed (SIMULATION) |
|---|---|
| S1 | A new form "Form-Q" was pushed on Friday. On Monday the profile read back equal to the repository file, but the first real job failed because a feature configuration was missing. The push note said "ready". |
| S2 | A hint edit made the reported document correct. On a release set of 20 documents, 17 are unchanged, 1 is better and 2 are worse on the target field. The summary says "fixed". |
| S3 | A regression case was added after a business report. It passes on the broken build and on the fix. The run summary shows 0 fields scored for that case. |
| S4 | A model arm scores 0.84 against a baseline of 0.85; the three baseline repeats range from 0.83 to 0.86. The deployed settings name the new model, but the call events in the logs show the old model name. |
| S5 | A slide reads "new setup p95 2.1 s, old setup p95 3.4 s, n = 5 each". It gives no other detail. |

## Exercise 2: Run a checklist on an invented change

- **Goal:** apply the config-push checklist to a change note and decide go or no-go.
- **Materials:** the change note below; Checklist 2 of Appendix E, "Before pushing config to a shared environment".
- **Steps:** (1) Read the note once. (2) For each of the ten rows mark the matching check PASS, FAIL or UNKNOWN. (3) Write go or no-go and the three things you would fix first. (4) Say who may run the push.
- **Time:** 4 minutes (ILLUSTRATIVE).
- **Think about:** which rows cannot be judged from the note alone, and what you would ask for to judge them.

SIMULATION data: change note for a push of a new profile and a new feature configuration of "Form-Q" to PROD.

| Row | What the note says (SIMULATION) |
|---|---|
| R1 Source | Pushed from the branch `form-q-draft`, last commit yesterday, not yet merged |
| R2 Backup | Taken two days ago; no second backup planned |
| R3 Diff | A list of the new keys only |
| R4 Way back | "Restore the backup if needed"; never rehearsed; nothing said about items the push creates |
| R5 Environment | PROD, typed in the note; the active login is not stated |
| R6 Stores | Dry-run output attached for the profile script; the feature configuration is not mentioned |
| R7 Order | Config goes today; the code release is "next week" |
| R8 Dry run and approval | Dry run for the profile only; approval is "verbal" |
| R9 Proof | "The script prints success" |
| R10 Who and where | The assistant runs the push from a shell where a cloud login from yesterday's test run is still exported |

## Exercise 3: Spot the violated lesson

- **Goal:** recognise which lesson an incident note breaks, even when it is told in other words.
- **Materials:** the four incident notes below; the lesson cards; the case index of page 8 if you want a similar story.
- **Steps:** (1) For each note name the main lesson id and, if there is one, a second. (2) Write the control that would have stopped it, with its layer. (3) Say what the team did right, if anything.
- **Time:** 4 minutes (ILLUSTRATIVE).
- **Think about:** which notes show a lesson broken by an action, and which by something left undone.

SIMULATION data: four incident notes from an invented team.

| # | Incident note (SIMULATION) |
|---|---|
| I1 | A release summary says "the intermittent failure was model drift and the fix is verified". Evidence attached: one local run on the reported document, no repeats. A closed ticket on the same form had failed again earlier with the same image, config and input, and nobody checked the cause. |
| I2 | The scoreboard fell 4 points on Monday. A new frozen ground-truth version had been created last month; the run plan and two constants still name the older version. Someone proposes reverting the model. |
| I3 | A new colleague commits a test configuration that contains a real gateway key, "only for development, the quick way". The reviewer approves because the file is small and no tool objected. |
| I4 | On the evaluation harness a small tick mark reads empty; in production the same document reads correctly. The team rewords the prompt for two days. The harness trace shows a page 1000 pixels wide and the production trace 780; nobody compared them. |

## Exercise 4: Plan to adopt three lessons

- **Goal:** turn lessons into three controls a small team can run, with owners, effort and a review date.
- **Materials:** the team data below; the control register of Appendix A; the "move up a layer when a rule is broken twice" section of page 2.
- **Steps:** (1) Pick three lessons from the incident log. (2) For each fill one register row: lesson id, control, layer, owner role, where it lives, effort estimate in hours (ILLUSTRATIVE), review date, what it does not catch. (3) Mark any control that nothing enforces as advice. (4) State one lesson you left out and why.
- **Time:** 4 minutes (ILLUSTRATIVE).
- **Think about:** whether your three choices fit the capacity, and whether you started at the cheapest layer.

SIMULATION data: an invented team of 6 and its last quarter.

| Event in the last quarter (SIMULATION) | Times |
|---|---|
| Config pushed from an unmerged branch; live behaviour changed | 2 |
| Two runs compared although their ground-truth versions differed; nobody noticed | 3 |
| A report sent with an unproven cause, later contradicted | 2 |
| A key found in a tracked test configuration | 1 |
| A prompt edit accepted on one document; two other documents got worse | 4 |

| Constraint (SIMULATION) | Value |
|---|---|
| Improvement capacity | 3 hours per week for 4 weeks |
| New tooling budget | none; at most one small script, and only for a rule already broken twice |
| Review cadence | monthly team meeting |

## Exercise 5: Resolve a tension between two packages

- **Goal:** read two pieces of advice that seem opposite and decide which one fits the symptom.
- **Materials:** the advice and the table below; page 8, section on tensions, if you need a hint about where to look.
- **Steps:** (1) Say which advice applies to this symptom, or how each applies. (2) Write the one change you would make and the one check you would run afterwards. (3) Write one sentence that reconciles the two.
- **Time:** 3 minutes (ILLUSTRATIVE).
- **Think about:** what the empty reads cluster on, and what a wider band brings in with it.

SIMULATION data: two pieces of advice from two invented packages, and a field "T" read through a crop band whose top edge is at 0.50 of the page height on every layout variant.

| Advice | Wording |
|---|---|
| Advice A | "When empty reads appear on a layout, widen the region overlap generously." |
| Advice B | "Move the one wrong edge. Do not widen every crop." |

| Variant | Documents | Empty reads of T | Table header row starts at | What sits above the table |
|---|---|---|---|---|
| V1 | 20 | 0 | 0.55 | a title block from 0.30 to 0.40 |
| V2 | 18 | 11 | 0.46 | nothing above the header row |
| V3 | 15 | 0 | 0.57 | a stamp from 0.32 to 0.42 |

## Facilitation notes

- **Setup (2 minutes before the clock starts):** pairs, one sheet per pair, the lesson tables and Appendix E open. Say that wrong answers are useful and that the key is read afterwards.
- **Timekeeping:** call time at each estimate. If a pair is stuck, give the layer question ("what is the cheapest thing that stops this every time?") rather than the lesson id.
- **Mixed pairs work best:** an engineer with a manager or a PM, an SRE with a QA reader. The disagreements are the point.
- **Keep the answers off the wall:** read Appendix F aloud only after all pairs have finished an exercise, and ask each pair what it would still not catch.
- **If you have 5 minutes:** run Exercise 1 only. If you have 10: run Exercises 1 and 3.
- **Adapt it:** replace an invented table with an anonymised case from your own team, keeping values, identifiers and customer data out of the sheet.
- **Close:** each person writes one row of the control register for the lesson they would adopt first, and who owns it.

## Key takeaways

1. A symptom maps to a lesson, and the lesson to the cheapest layer that can enforce the control; say what that layer cannot catch.
2. A checklist is used by marking each check PASS, FAIL or UNKNOWN; UNKNOWN is a result and points to what you must ask for.
3. The same lesson shows up in different words; learn the shape of the failure, not the wording of one story.
4. An adoption plan fits the capacity, starts at the cheapest layer and names an owner and a review date.
5. Advice that seems to disagree is usually advice for different symptoms; read the symptom first.

---

Related: [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix E: Decision Checklists]] | [[Appendix F: Workshop Exercise Answer Key]]

Navigation: Previous: [[8. Cross-Package Themes, Tensions and Case Index]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
