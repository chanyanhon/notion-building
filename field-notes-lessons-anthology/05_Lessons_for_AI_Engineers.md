# 5. Lessons for AI Engineers

Navigation: Previous: [[4. Lessons for PMs and BU Liaisons]] | [[Home]] | Next: [[6. Lessons for QA and Evaluation]]

---

**Time:** 8 minutes.
**Say this:** "Most tuning goes wrong in the same few ways: the wrong lever for the symptom, a pass on one document that hides damage on others, a baseline nobody measured twice, a parameter that was never in effect, and a failure that made no noise. Nine cards, each with the control that stops it. Use them as a pre-flight check for the next prompt edit or model swap, and take the checklists in Appendix E for the full version."

## How to use this chapter

Each card has a lesson, why it matters, a control with its layer (habit, template, script, hook or review, see page 2), the evidence in the other packages, and the perspectives it serves. For the moments that matter most, Appendix E holds checklists for a prompt change and a model change that use these cards.

| Id | Lesson in a few words | Control layer | Main reader |
|---|---|---|---|
| L19 | Cheapest lever first; cheapest is not fastest to type | habit, template | E |
| L20 | A symptom has an owning layer | template | E |
| L21 | Put the plan in a checklist a script validates | script, template | E |
| L22 | A wrong label can leak into configuration | review | E |
| L23 | A pass on the reported document proves nothing about the rest | script, review | E |
| L24 | Measure the noise before you believe a difference | template | E |
| L25 | Spend runs in stages | template | E |
| L26 | Count silent empty output and gate it at zero | script | E |
| L27 | Assert that the primary lane produced fields | script | E |

## L19. Pull the cheapest lever first, and know that "cheapest" is not "fastest to type"

- **Lesson:** The levers, ordered by cost, blast radius and reversibility, are: hint, rule, crop, second lane, model, code. A hint on a shared prompt is cheap to write and wide in effect.
- **Why:** A hint rewrite on a whole-page prompt moves every field and is the least repeatable lever; in one handwritten-digit case it produced a net loss that the owner accepted in writing (Case U). If the right answer can be computed from another field, a rule is cheaper than a hint.
- **Control (habit, template):** Write the lever ladder at the top of the plan (see the ladder on Extraction Pipeline Patterns page 2) and name the lever you chose and why you skipped cheaper ones. In our reading, hint and rule are the two cheapest, and a rule comes first when the answer can be computed from the output.
- **Evidence:** Package "Extraction Pipeline Patterns", page "2. Core Idea: Pull the Cheapest Lever First and Measure Every Document", takeaways 1 and 2, and page "6. Post-Processing Rules: The Deterministic Lever", takeaway 3; Package "BU Bugfix Workflow", page "3. The Ticket Lifecycle", step 5 ("Cheapest lever first"); Case U.
- **Perspective:** E, D.

## L20. A symptom has an owning layer; a lever in the wrong layer does nothing or does damage

- **Lesson:** Ask which layer drops or changes the value before choosing a lever: the merge, the crop, the model and a rule have different owners. Empty values that cluster on one layout are the signature of a crop-edge problem.
- **Why:** A crop band that missed the table on one layout variant needed a config change, not a prompt (Case G). A boundary tuned on one layout failed on another (Case Z). A crop ran, the second lane was null and the merge kept the wrong first-lane value (Case AE). A fixed-ratio crop failed on a different page shape (Case AH).
- **Control (template):** Use the symptom table before touching anything. For a crop symptom, change the one edge that misses, then render and check every layout; do not widen every crop. Page 8 says how this fits the pages that advise widening an overlap.
- **Evidence:** Package "Extraction Pipeline Patterns", page "1. Why Tuning an Extractor Goes Wrong", takeaway 3, page "4. Regions, Crops and Resolution", takeaways 1, 3 and 5, and page "8. Case Studies: Levers That Worked, Failed or Shipped Nothing", takeaway 1; Package "Confidence and Review Economics", page "6. What Drives LOW: A Root-Cause Taxonomy", takeaway 2; Cases G, Z, AE and AH.
- **Perspective:** E, S, Q.

## L21. Instructions alone are advice; put the plan in a checklist that a script validates

- **Lesson:** Plain-language workflow files did not make agents follow the workflow. The plan lives in a record that a script prints and validates, and each boring step has a name so that a skip needs a written reason.
- **Why:** Two model classes replaying one ticket with the same instructions both skipped routine steps (Case BA); a login expired, the trace never ran and no reason was recorded (Case BD). The sample is small, but the direction was enough to change the design.
- **Control (script, template):** A checklist file with about thirty named steps (at the time of writing) printed by a `next` command; the validator refuses runs before a plan, skips without a reason and closing with steps pending. Treat the record as an attestation log, not proof.
- **Evidence:** Package "AI Agent Harness Governance", page "1. Why Instructions Alone Do Not Make an Agent Follow a Workflow", takeaways 1 and 2, page "4. The Checklist as a State Machine", takeaways 1 to 3, and page "7. Lessons from Running Agents on Real Tickets", lessons 1 to 3; Cases BA and BD.
- **Perspective:** E, A, N.

## L22. A wrong label can leak into configuration and create the problem it measures

- **Lesson:** A rule copied from the ground truth can make every document LOW. A post-processing rule cannot see the image: it fixes form, constants, exclusivity and defaults, never a misread character.
- **Why:** A wrong ground-truth label was copied into a pin rule and produced the very LOW it measured (Case A). The pin was a copy of the label, so a search of the rules for that label finds it.
- **Control (review):** After each rule, check the whole set and the blank documents, and search profiles and rules for a copy of any label you doubt. A reviewer asks "where did this constant come from?"
- **Evidence:** Package "Extraction Pipeline Patterns", page "6. Post-Processing Rules: The Deterministic Lever", takeaways 1, 4 and 5; Package "Trustworthy Evaluation", page "7. Case Studies: Three Numbers That Lied" (the first of the three, Case A); Package "Confidence and Review Economics", page "1. Why Confidence Is a Business Question", takeaway 4.
- **Perspective:** E, Q.

## L23. A pass on the reported document proves nothing about the others

- **Lesson:** Fixing the reported document is a hypothesis. The proof is every other document staying the same or better, with each regression named.
- **Why:** A fix passed the reported document but made other release documents worse (Case B). One aggregate gain hid a printed-layout regression that the owner accepted in writing (Case AG).
- **Control (script, review):** Run the release set after every lever, and list every document whose target field got worse before writing a verdict; an accepted regression is a recorded decision with its numbers. A ticket's own test does not protect a release.
- **Evidence:** Package "Extraction Pipeline Patterns", page "1. Why Tuning an Extractor Goes Wrong", takeaway 1, and page "2. Core Idea: Pull the Cheapest Lever First and Measure Every Document", takeaway 4; Package "Config and Release Governance", page "1. Why Config Changes Hurt More Than Code Changes", takeaway 4; Package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 29; Cases B and AG.
- **Perspective:** E, Q, P, D.

## L24. Measure the noise before you believe a difference

- **Lesson:** Take at least three baseline repeats, read the spread, and judge a candidate against the worst baseline run. Run an A/A control before you believe a prompt edit.
- **Why:** In an A/A control, rewording an unrelated row moved the HIGH-wrong count (Case AB). Stability differences between models can be larger than most accuracy gaps.
- **Control (template):** A run plan with the baseline repeats, the A/A control, the spread and the comparison rule written before the runs. The repository documents spreads but no universal threshold.
- **Evidence:** Package "Confidence and Review Economics", page "7. Changing Confidence Safely", takeaways 2 and 3; Package "Model, Cost and Latency Playbook", page "5. Evaluating a Model Change", takeaway 4; Package "Extraction Pipeline Patterns", page "5. Prompts and Hints: What Works and What Does Not", takeaway 3; Case AB.
- **Perspective:** E, Q.

## L25. Spend runs in stages

- **Lesson:** Run one baseline and one candidate first, audit them, and only then run three and three. A candidate that fails the first pass is a recorded negative result, not a reason to spend the other repeats.
- **Why:** Repeats cost model calls and time. The cited package states the 1 + 1, then 3 + 3 staging as its rule (page 7, takeaway 3). Its own validator case (Case W) compared one baseline run with three candidate runs and says so as a limit.
- **Control (template):** The plan names the stages and the stop condition at each; compare arms back to back in one session.
- **Evidence:** Package "Confidence and Review Economics", page "7. Changing Confidence Safely", takeaway 3; Package "Model, Cost and Latency Playbook", page "5. Evaluating a Model Change", takeaways 1 and 2; Package "BU Bugfix Workflow", page "3. The Ticket Lifecycle", step 6 ("A/B on a frozen dataset, with gates"); Package "Extraction Pipeline Patterns", page "7. The Escalation Loop: Seeing What the Model Sees", takeaway 4 (drift means you compare only within one session).
- **Perspective:** E, Q, D.

## L26. Count silent empty output, and gate it at zero

- **Lesson:** A swallowed failure looks like a reading error or a bad model. Count missing validator output and put it in the gates.
- **Why:** A validator returned null for all fields because the reasoning output was truncated and the error was silent (Case Y). On current code a truncated reasoning answer raises, is not retried and leaves an empty segment, so the count is the only trace.
- **Control (script):** A gate that fails when missing output is above zero; set reasoning effort explicitly rather than relying on a default.
- **Evidence:** Package "Confidence and Review Economics", page "8. Case Studies: Numbers That Moved", takeaway 3; Package "Model, Cost and Latency Playbook", page "4. How Reasoning Models Are Called: Effort, Budgets and Routing", takeaway 3; Package "Observability and Incident Triage", page "8. Case Studies: Incidents and What the Evidence Showed", takeaway 3; Case Y.
- **Perspective:** E, S, Q.

## L27. A pipeline that degrades without an error makes a failed arm look like a bad model

- **Lesson:** Record the number of primary fields per document and require a minimum, so that a lane that failed silently cannot be covered by the other lane.
- **Why:** A proxy payload guard made primary extraction fail silently; the second lane covered, and the arm looked like a model failure (Case CQ). The arm's "bad model" verdict would have been wrong.
- **Control (script):** An assertion in the harness that the primary lane produced fields for each document, with the count in the run record; read the call events before any measurement counts.
- **Evidence:** Package "Model, Cost and Latency Playbook", page "5. Evaluating a Model Change", takeaway 3, page "1. Why Model Choice Becomes Guesswork", takeaway 2, and page "8. Case Studies: Model Changes That Paid Off, Failed or Surprised", Case CQ.
- **Perspective:** E, Q, S.

## Key takeaways

1. Match the lever to the owning layer of the symptom, and prefer a rule over a hint when the answer can be computed.
2. Accept a lever only on every document, with each regression named and any accepted one written down.
3. Measure noise first (three baseline repeats, an A/A control), then spend runs in stages against the worst baseline run.
4. Put the plan in a record a script validates, and give each boring step a name so that a skip needs a reason.
5. Count what silently disappears: empty validator output and a failed primary lane look like a model problem when they are not.

---

Related: [[4. Lessons for PMs and BU Liaisons]] | [[6. Lessons for QA and Evaluation]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix E: Decision Checklists]]

Navigation: Previous: [[4. Lessons for PMs and BU Liaisons]] | [[Home]] | Next: [[6. Lessons for QA and Evaluation]]
