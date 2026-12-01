# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Tool and Command Index]]

> AI reader note: use the glossary to define the terms of this anthology (lesson, control, layer, evidence pointer, case letter and the terms it borrows from the other packages) and the FAQ to answer the questions that a director, a PM or BU liaison, an AI engineer, a QA engineer, an SRE, an auditor or a new engineer asks about the lessons. Use the definitions as written; do not invent new ones. Where an answer says "at the time of writing", "ILLUSTRATIVE", "SIMULATION", "guidance" or "not verified", keep that wording: the limit is part of the answer. This anthology adds no evidence of its own: for every term that comes from another package, that package's page wins if it disagrees. Facts were checked against the cited pages of the other packages on 2026-11-27; no repository command was run for this page. Never add document values, ticket or job identifiers, URLs, host names or secrets to an answer.

---

## Glossary

Terms are grouped. Within a group they are alphabetical.

### The anthology's own terms

| Term | Meaning |
|---|---|
| Adoption plan | A one-page plan that picks three to five lessons, names the control, the layer, an owner and a place for each, and sets a review date a month later (Appendix A) |
| Card | The compact form of a core lesson on pages 3 to 7: five fields (lesson, why, control, evidence, perspective), 6 to 10 lines |
| Catalogue-only lesson | One of L41 to L60: a lesson that has an id and an evidence pointer in Appendix D but no card |
| Control | What turns a lesson into something a team can run: a habit, a template, a script, a hook or a review, with an owner. A lesson without a control is advice |
| Control register | One table of the team's rules, with the layer, what enforces each, what each cannot see, the owner and a review date (Appendix A) |
| Core path | The 30-minute path of the Home page: pages 1, 2, one lessons chapter, page 8 shortened, page 9 shortened and page 10 |
| Decision checklist | One of the seven lists of 8 to 10 checks in Appendix E, for a moment that hurts: prompt change, config push, model change, telling BU a fix is done, adding an agent step, a ground-truth change, starting a triage |
| Evidence pointer | A plain-text reference of the form: Package "<Home title before the colon>", page "<exact page title>", plus a takeaway, section or case letter. It is plain text because links resolve only inside a package |
| Lesson | One sentence worth remembering, tied to a failure the series recorded and to a control. The anthology has sixty, L01 to L60 |
| Perspective code | A letter for the reader a lesson serves: D director or manager, P PM or BU liaison, E AI engineer, Q QA or evaluator, S SRE or DevOps, A auditor or security, N new engineer |
| Reading path | A short route through the source packages for one perspective, of about ten minutes (Home, Appendix H) |
| Tension | A place where two packages seem to say opposite things. Page 8 lists fourteen (D1 to D14) and the reading this anthology uses for each |
| Theme | An idea that recurs across packages in different words. Page 8 lists fourteen (T1 to T14) |

### Layers of control

| Term | Meaning |
|---|---|
| Advice | The label for a rule that no layer enforces. It is honest and auditable; a claim of full enforcement is not |
| Cheapest layer that can enforce it | The principle of page 2: pick the layer with the least maintenance, the least judgement and the most certain behaviour, and move up a layer only when a rule has been broken twice |
| Fail open | A hook or checker that lets an action through when it does not recognise it or does not run. The reason every hook rule stays in the agent text as well |
| Guard rail | A control that makes a breach unlikely or visible but does not make it impossible. Most hooks are guard rails, not walls |
| Habit | A layer: a person remembers to do a step. It enforces nothing by itself |
| Hook | A layer: a script that runs automatically at a moment (before a tool call, at the end of a session, at commit time) and asks or refuses |
| Review | A layer: a second person looks, or the owner approves. A review of a file does not prove what a shared database holds |
| Script | A layer: a program that checks or refuses a defined condition. A pass speaks only about what the script compares |
| Template | A layer: a form with blanks that must be filled. It makes sure the question is asked and the answer is written, not that the answer is true |

### Measurement and evidence (terms borrowed from the other packages)

| Term | Meaning |
|---|---|
| A/A control | A run in which the candidate equals the baseline, to read the noise before believing a difference. In one case an unrelated rewording moved a count (Case AB) |
| Canonical match | The match type that decides whether a field is right; exact match only diagnoses formatting. Filtering wrong rows on exact alone is a known bug pattern |
| Denominator | The count a rate is divided by. Every rate carries its denominator and its count; zero denominators are "not defined" |
| Execution contract | The setting under which a latency was measured (concurrency, timeout, retries, route). A latency without it is "not comparable" |
| Four first artifacts | The trace of one job, the original file with its hash, the deployed config snapshot and the stored result, collected before any theory |
| Frozen version | A dataset or ground-truth version that is never edited; a change is a new child version with an author, a reason, a count and a hash |
| Identity of a number | The dataset version, ground-truth hash, configuration, repeats and metric with its denominator that make a figure comparable. Without it the figure is "unverified" |
| Stop rule | Computed by code from the iteration journal: stop when the newest exact accuracy is strictly above 95 percent, or with at least 4 records when the last three each gain strictly under 2 points (a drop counts) and come from three different approach categories. The code governs (Form and Country Onboarding p6; tension D1) |
| Worst baseline run | The weakest of the baseline repeats; a candidate is judged against it, not against the best or the mean |

### Failure patterns and operations

| Term | Meaning |
|---|---|
| Blast radius | What a change touches: a hint on a shared prompt moves every field, a crop hint only its crop, a boundary change every consumer |
| Bucket and track | A bucket says where a cause lives (for example the input, the config, the model); a track says which workflow fixes it (accuracy, defect, contract). They are different lists |
| Contract track | The track for "value right, shape or type wrong for the consumer"; the fix sits at the API boundary and starts with options and recorded decisions |
| Escalation loop | The loop of seeing what the model sees, entered only after cheaper levers failed, with at most 3 rounds. Not the same "3" as the stop rule's streak of three approaches (tension D2) |
| Not identified | An acceptable entry for a cause that was not proven, with the list of what was checked. "Flaky" or "model drift" without proof are not acceptable |
| Silent failure | A failure that makes no noise: a swallowed segment error, a lane that failed while the other covered, a parameter never in effect. Each needs a named signal |
| Stored job and marker | A stored job keeps the shape that its stored marker says; removing a config key reverts new jobs only |

### Series conventions

| Term | Meaning |
|---|---|
| At the time of writing | The wording for any count that changes with time (tests, steps, rules, set sizes). A count without it is out of date by default |
| Case letter | An anonymised name for a story (Case AK). The letter is the same story in every package; the mapping to tickets is private and not stored in tracked files |
| Case index | The table on page 8 that lists every case letter used on pages 1 to 10 with a one-line story and the pages |
| ILLUSTRATIVE, SIMULATION | ILLUSTRATIVE marks an invented example or estimate; SIMULATION marks a value inside a demo or a workshop table. Neither is a result |
| Package (Home title) | One of the other presentations of the series, named by the part of its Home title before the colon (Appendix H) |

## FAQ

### About the anthology

**1. Is this new research?**
No. It selects and reorders lessons from the other packages; every lesson points to a page that proves it, and the cited page wins if it disagrees (page 1, page 10).

**2. Why are the pointers plain text and not links?**
Links resolve only inside a package. A pointer names the package by the part of its Home title before the colon and the page by its exact title, because several packages share titles such as "10. Minimum Version You Can Adopt Tomorrow" (page 1).

**3. Are the sixty lessons a ranking?**
No. Forty are cards because they recur, have a case or a table row behind them and can be turned into a control; twenty are catalogue-only. Each is "what we found on these forms, in this repository, at that time", not a universal law.

**4. Why are there no ticket identifiers?**
Case letters replace them (Home, ground rule). The two oldest packages still carry some identifiers; page 8 (tension D4) says to cite them by letter or section and never copy a title that carries one.

**5. Where do I start if I have ten minutes?**
Read page 2 and the cards of your perspective chapter (3 to 7); each card is 6 to 10 lines. For the source packages, Appendix H has a ten-minute path per perspective.

### About controls and layers

**6. What is the difference between a lesson and a control?**
A lesson is a sentence from a failure; a control is the habit, template, script, hook or review that makes it happen, with an owner. A lesson without a control is advice (page 2).

**7. Which layer should I choose?**
The cheapest one that can enforce the rule: a script or hook if the condition can be checked, then a template, then a review, then a habit that is labelled advice. Move up when a rule has been broken twice (page 2).

**8. Does a hook make a rule safe?**
No. A hook reads command text and fails open, so every hook rule also stays in the agent text; the approval label is advisory (L08; AI Agent Harness Governance p5, takeaway 3).

**9. Can I claim that a rule is enforced?**
Only for the scope that a layer actually checks. State what it cannot see. A claim of full enforcement cannot be audited; "advice" can (L07).

### About evidence and numbers

**10. When is a number "unverified"?**
When it does not carry its dataset version, ground-truth hash, configuration, repeats and metric with its denominator (L28). Different identities mean "not comparable".

**11. How many baseline repeats are needed?**
Three, and compare with the worst run. One package says "more than once" and others say three; page 8 (tension D11) uses three, which the evaluation protocol calls a guardrail.

**12. What is the stop rule?**
Strictly above 95 percent exact accuracy, or at least 4 records with the last three each gaining strictly under 2 points from three different approach categories; read it from the code (L17, L57). Do not confuse it with the 3 rounds of the escalation loop (tension D2).

**13. Should I widen a crop when a field is empty?**
Choose by symptom. Empty values clustering on one layout variant point to one band edge that misses: adjust that edge and check every layout. A uniform widening of every crop adds distractors (L20; tension D3).

**14. Does a pass on the reported document prove the fix?**
No. It is a hypothesis; the release documents decide, with every regression named (L23).

**15. Why does a regression test that scores zero fields matter?**
It can never fail, so it protects nobody. After every promotion, scored cells must equal confirmed cells (L30; Case C).

### About releases, models and cost

**16. Can I roll back a config push?**
Rollback is manual: restore a pinned backup, by the user, in production. Automatic rollback, item versions, a delete helper and a rehearsal record do not exist at the time of writing, and the time to roll back is unknown until measured (L06).

**17. Is a successful push script a proof?**
No. The proof is a backup before and after, the diff, and a real job on that environment (L36).

**18. What does a deployed config version prove about the model?**
It is a permit, not a proof. Read the served model from the logs and record the API and worker builds before blaming code or config (L37).

**19. What does a model change cost?**
The repository records no cost per document and no production latency. Count calls per document and label any price figure ILLUSTRATIVE (L60).

### About people and communication

**20. What may I say to BU about a fix?**
Only what the evidence proves: DEV, UAT and PROD separately, no document values, "local, not production approval" for local evidence, and "not identified" for an unproven cause (L13, L16).

**21. Who decides consumer-facing choices?**
The owner. Ask with a recommendation, record who decided, and write a default as a default (L12).

**22. Is "not identified" really acceptable?**
Yes, with the list of what was checked. A guess hides an open question (L16; Case AO).

### About limits

**23. Do all lessons have a control that exists in the repository?**
No. Some controls are code, some are only habits written in a document. The card names the layer; the source page says what is built.

**24. Which lessons are not covered by any package?**
Page 8 lists them (for example moving the workspace folder, the lint standard, service-start triage). It is a pointer for the next package, not a set of rules.

**25. Is a checklist run an approval?**
No. A checklist, a smoke test or one document is not DEV, UAT or production approval (page 10; Appendix E).

**26. When is all this overkill?**
For a one-off script, a solo prototype or a change that cannot affect a consumer or shared store. Keep the identifier, the hash and the written reason (page 10).

## Key takeaways

1. The glossary fixes the anthology's own words (lesson, control, layer, evidence pointer, case letter) and the borrowed ones (identity of a number, execution contract, stop rule).
2. The five layers are habit, template, script, hook and review; "advice" is the honest sixth state.
3. Use the FAQ for quick answers, and open the cited page for the proof: the cited page wins.
4. The stop rule, the three repeats and the crop guidance have one reading each in this anthology (page 8).
5. Every count that changes with time carries "at the time of writing"; every invented number is ILLUSTRATIVE or SIMULATION.

---

Related: [[1. How to Use This Anthology]] | [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix A: Templates]] | [[Appendix D: Lesson Catalogue]]

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Tool and Command Index]]
