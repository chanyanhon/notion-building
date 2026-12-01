# 3. Lessons for Directors, Managers and Auditors

Navigation: Previous: [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[Home]] | Next: [[4. Lessons for PMs and BU Liaisons]]

---

**Time:** 8 minutes.
**Say this:** "You do not need the scripts. You need to know who owns what, where private values live, what a confidence label means, what a push and a rollback really give you, and which rules are enforced and which are advice. Nine cards. For each one, ask your team the control question, and ask to be shown the control."

## How to use this chapter

Each card has a lesson, why it matters, a control with its layer (habit, template, script, hook or review, see page 2), the evidence in the other packages, and the perspectives it serves. Cards L01 and L02 are also the right start for a new engineer. Pointers are plain text; open the named page to check the claim.

| Id | Lesson in a few words | Control layer | Main reader |
|---|---|---|---|
| L01 | One owner, one home, one checker | template, script | A |
| L02 | Privacy is a property of the layout | template, review | A |
| L03 | HIGH and LOW route work; they are not truth | habit, template | D |
| L04 | Confidence creates two bills | template | D |
| L05 | Three questions before any push | template, review | D |
| L06 | Rollback is manual and was not rehearsed | review | D |
| L07 | Put each rule at the cheapest enforcing layer | template | A |
| L08 | Hooks are guard rails; approval is a label | script, review | A |
| L09 | A model is a role-fit decision on four axes | template | D |

## L01. Give every artifact one owner, one home and one checker

- **Lesson:** Every artifact (a config file, a dataset, a note, a mirror) has an owner, a home and a checker. If one of the three is missing, write it down as a known gap.
- **Why:** Past incidents (a sync overwrite, drift between copies, stale pins, a committed key, test contamination) each came from a missing owner, home or checker.
- **Control (template, script):** An owner table with three columns, where "none yet" is an allowed entry. The checker is a script where one exists; where it does not, the table says "manual".
- **Evidence:** Package "Repository Architecture and Artifact Management", page "2. Core Idea: Every Artifact Has One Owner, One Home and One Checker", takeaway 1; page "1. Why a Multi-Component Repo Feels Overwhelming", takeaway 3; page "8. Case Studies: Incidents That Shaped the Layout", Incident 1 (Case BJ, a sync client wrote old files over new ones).
- **Perspective:** A, D, N, E.

## L02. Privacy is a property of the layout

- **Lesson:** An ignored path is a private path. Tracked files hold counts, hashes, field names and identifiers; values stay in ignored folders.
- **Why:** A key once committed to a test configuration reached branch history, and removing it from the latest commit does not remove it from history. "Only a development key" was the excuse.
- **Control (template, review):** A layout rule plus a check with `git check-ignore -v` on the folders that must be private; keys come from environment variables with an example file in the repository. The scan of tracked files and history before a first push is manual today.
- **Evidence:** Package "Repository Architecture and Artifact Management", page "7. Privacy by Layout", takeaways 1, 2, 3 and 5; page "8. Case Studies: Incidents That Shaped the Layout", Incident 3 (Case BG); Package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 25 (a Note-class lesson).
- **Perspective:** A, S, N, D.

## L03. HIGH and LOW are a routing signal, not a statement of truth

- **Lesson:** HIGH means "straight through" and LOW means "look at it". Agreement between two readers is not truth, and disagreement is not error.
- **Why:** If a manager reads LOW as "wrong" and HIGH as "right", the review budget and the risk are both misjudged; a correct LOW is the system working.
- **Control (habit, template):** When a number is quoted, ask for the field, the denominator with its count, and the ground truth it was measured against. A LOW is a symptom: read both raw values and the match type before choosing a fix.
- **Evidence:** Package "Confidence and Review Economics", page "1. Why Confidence Is a Business Question", takeaways 1, 4 and 5 (Cases S and A); page "2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee", takeaways 1, 4 and 5; page "6. What Drives LOW: A Root-Cause Taxonomy", takeaway 5.
- **Perspective:** D, P, E.

## L04. Confidence turns one quality number into two bills

- **Lesson:** Review hours and silent wrong values are two costs. The repository measures the rows; the business supplies the minutes per row and the cost of one wrong value.
- **Why:** The same accuracy can hide a large change in workload, as the validator upgrade showed (Case W). A threshold chosen without those two inputs is a guess.
- **Control (template):** Write each threshold choice as a decision record with an owner, its parameters and a review date. The page's break-even idea is ILLUSTRATIVE and needs your own two inputs.
- **Evidence:** Package "Confidence and Review Economics", page "5. From Metrics to Review Workload and Risk", takeaways 1, 2 and 5; page "1. Why Confidence Is a Business Question", takeaways 2 and 3 (Case W). Weakest card of the set: it depends on figures only the business has.
- **Perspective:** D, P.

## L05. Answer three questions in writing before any push

- **Lesson:** Which commit, what is there now, and how do I go back.
- **Why:** A feature branch pushed to a shared environment before its code changed live behaviour (Case AK). A pull request reviews a file; it does not prove what the shared tables hold.
- **Control (template, review):** A one-page push note with the three answers; the source is a clean checkout of the merged branch, and production writes are run by the user, with the assistant preparing and verifying read-only.
- **Evidence:** Package "Config and Release Governance", page "2. Core Idea: Every Change Has a Source, a Gate and a Way Back", takeaways 2 to 4; page "10. Minimum Version You Can Adopt Tomorrow", takeaway 2; page "1. Why Config Changes Hurt More Than Code Changes", takeaway 2; Case AK.
- **Perspective:** D, S, A.

## L06. Rollback is manual, and nobody has rehearsed it

- **Lesson:** Rollback means restoring a pinned backup (config) or redeploying the previous image (code), by the user. Automatic rollback, item versions, a delete helper and a rehearsal record do not exist.
- **Why:** We do not know whether a restore removes items the push created, and the time to roll back is unknown until measured. A manager who assumes an undo button will promise what the system cannot do.
- **Control (review):** Name the triggers and the person who decides; plan the manual delete for new forms; rehearse once in UAT, including an item the push creates, before you need it.
- **Evidence:** Package "Config and Release Governance", page "7. Rollback and Its Honest Limits", takeaways 1 to 5; page "10. Minimum Version You Can Adopt Tomorrow", takeaway 5. No case letter.
- **Perspective:** D, S, A.

## L07. Put each rule at the cheapest layer that can enforce it, and label the rest advice

- **Lesson:** A rule has two parts: what it says and what stops a breach. Most teams write only the first.
- **Why:** Instruction text rots like code, and a green check can mean nothing: a regression case scored zero fields (Case C) and a test suite ran against a real service because of an exported login (Case AN).
- **Control (template):** A control register: for each rule, the layer that enforces it, what that layer cannot see, and the label "advice" where nothing enforces it. An auditor can work with that; a claim of full enforcement cannot be checked.
- **Evidence:** Package "AI Agent Harness Governance", page "2. Core Idea: Layers of Control and What Each One Can Enforce", takeaways 3 to 5 (Cases C and AN); page "1. Why Instructions Alone Do Not Make an Agent Follow a Workflow", takeaway 4.
- **Perspective:** A, D, E.

## L08. Hooks are guard rails, and "approved" is a label

- **Lesson:** A hook reads command text and fails open, so every hook rule stays in the agent text as well. The checklist's approval flag is advisory, evidence is optional and the deciding label is self-declared: read the record as an attestation log.
- **Why:** Two replays of one ticket by two model classes both skipped routine steps with the same instructions (Case BA); a text matcher misses other spellings and some tools (Case BH).
- **Control (script, review):** Test the scripts with unit tests and the agent with cold-start replays on a fixed scorecard; for audit, pair the record with instruments that verify (a dataset tool, test results, commit messages). The replay sample is small and ranks nothing.
- **Evidence:** Package "AI Agent Harness Governance", page "5. Hooks, Approvals and Privacy Rules", takeaway 3; page "4. The Checklist as a State Machine", takeaways 4 and 5; page "6. Testing the Harness Itself", takeaways 1 and 2; page "7. Lessons from Running Agents on Real Tickets", lessons 8, 9 and 11 (Cases BA and BH).
- **Perspective:** A, E, D.

## L09. A model is a role-fit decision, measured on four axes

- **Lesson:** Choose a model per role (reader, second reader, box drawer, classifier) and measure accuracy, stability, latency and cost against a baseline that was also measured. Every result is "on these forms, this data, at that time", never a ranking.
- **Why:** Accuracy alone shortlists models that retries, wall time or blank-field habits later rule out; the repository records no cost per document and no production latency.
- **Control (template):** A four-axis scorecard in which a missing axis reads "not recorded", the gates and rollback written before the run, and any estimate labelled ILLUSTRATIVE. One failed gate means a written decision, not a quiet ship.
- **Evidence:** Package "Model, Cost and Latency Playbook", page "2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes", takeaways 1 to 5; page "1. Why Model Choice Becomes Guesswork", takeaways 3 to 5.
- **Perspective:** D, E, P.

## Key takeaways

1. Ask for the owner, the home and the checker of anything that matters; "none yet" is an honest answer.
2. Keep private values out of tracked files by layout, and know that the scan before publishing is manual.
3. Do not read HIGH and LOW as true and false, and do not approve a threshold without the business's two inputs.
4. Before a push, expect three written answers; before a rollback is promised, expect a rehearsal.
5. Ask which of your rules are enforced and which are advice, and ask to see the control register.

---

Related: [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[4. Lessons for PMs and BU Liaisons]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix D: Lesson Catalogue]]

Navigation: Previous: [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[Home]] | Next: [[4. Lessons for PMs and BU Liaisons]]
