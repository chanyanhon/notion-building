# 4. Lessons for PMs and BU Liaisons

Navigation: Previous: [[3. Lessons for Directors, Managers and Auditors]] | [[Home]] | Next: [[5. Lessons for AI Engineers]]

---

**Time:** 8 minutes.
**Say this:** "You stand between the people who report a problem and the people who fix it. Your job is to ask the right first question, to make sure the choices the consumer will feel are written down with a name next to them, and to say only what the evidence proves. Nine cards. The most useful one to remember: a right value can still be the wrong shape."

## How to use this chapter

Each card has a lesson, why it matters, a control with its layer (habit, template, script, hook or review, see page 2), the evidence in the other packages, and the perspectives it serves. Pointers are plain text. The older packages have no takeaway lists; for them the pointer names a step or a section.

| Id | Lesson in a few words | Control layer | Main reader |
|---|---|---|---|
| L10 | A right value can be the wrong shape for the consumer | habit, template | P |
| L11 | Write two or three options with blast radius first | template | P |
| L12 | Consumer-facing choices belong to the owner | template | P |
| L13 | Say only what the evidence proves | template, review | P |
| L14 | Stored jobs keep their stored shape | habit, template | P |
| L15 | The stored original is the evidence; the reporter's copy is a lead | habit, template | P |
| L16 | "Not identified" is an acceptable entry | template, review | P |
| L17 | Stopping is an outcome | script, template | P |
| L18 | Notes age faster than code | habit, review | P |

## L10. A right value can still be wrong for the consumer

- **Lesson:** "Right against the document" is not the same as "right for the consumer". Before touching a model or a prompt, ask which judge is complaining (the source page names four judges who can call the same output wrong).
- **Why:** A field that holds the correct text can still be rejected because the consumer needs a list, or a field that does not exist on the form was asked for (Cases F and P). Treating those as accuracy bugs wastes a fix cycle.
- **Control (habit, template):** Compare the stored value with the stored original first, then choose the track: accuracy, defect or contract. The contract test is "value right, shape or type wrong for the consumer". When the track is unclear, ask one specific question instead of guessing.
- **Evidence:** Package "Contract Changes and Stakeholder Communication", page "1. Why Right Values Still Get Rejected", takeaways 1 and 2; page "3. Accuracy, Contract or Defect: Choosing the Track", takeaways 1, 2 and 5 (Cases F and P).
- **Perspective:** P, E, N.

## L11. Write two or three options with blast radius before anyone codes

- **Lesson:** A change that affects the consumer gets two or three written options, each with what it touches, and the rejected option stays in the record with its reason.
- **Why:** A first design put list types inside the pipeline (schema, bundle, confidence code, router map). It was rejected before experiments, and the work restarted at the API boundary (Case EN). The written options made that cheap.
- **Control (template):** An options page in the handoff: option, blast radius, price, who must change what. Doing nothing, a profile post-processing rule and a second field are real options.
- **Evidence:** Package "Contract Changes and Stakeholder Communication", page "4. Design Options and Blast Radius", takeaways 1, 4 and 5; page "8. Case Studies: Contract and Communication Cases", Case EN.
- **Perspective:** P, E, D.

## L12. Consumer-facing choices are the owner's, and they are recorded with a name

- **Lesson:** Four choices belong to the owner: the empty value, a type change, behaviour for stored jobs and which branch continues. Ask with a recommendation, record who decided, and write a default as a default.
- **Why:** A choice nobody wrote down surprises the consumer later. The recorded label of who decided is only as good as the person recording it.
- **Control (template):** A decision record with a stable key per question, a choice in words and a decider (user, default, BU or owner). Count the four keys by hand: the tool only refuses an empty decision list on the contract track.
- **Evidence:** Package "Contract Changes and Stakeholder Communication", page "6. Decisions to Record and Who Makes Them", takeaways 1 to 5.
- **Perspective:** P, D, A.

## L13. Say only what the evidence proves

- **Lesson:** Name DEV, UAT and PROD separately, put no document value in a message, call local evidence "local, not production approval", and correct a wrong comment with a new comment.
- **Why:** A release report was once drafted with adjectives and with causes asserted without proof (Case BK). A status is a promise to the person who reads it. Exact match unchanged but a few confidence cells flipping in every repeat was reported as open, not as approved (Case ES).
- **Control (template, review):** Four messages for four readers with fixed structure; counts, run identifiers and dates instead of adjectives; a Jira status moves only after the evidence step.
- **Evidence:** Package "Contract Changes and Stakeholder Communication", page "7. The Message Set: Jira, PM, BU, Manager", takeaways 1 to 4; page "1. Why Right Values Still Get Rejected", takeaway 5; Package "BU Bugfix Workflow", page "4. Stopping Repeat Bugs and BU Blame", section "6. Honest status in Jira"; Package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 28 (Cases BK and ES).
- **Perspective:** P, A, D.

## L14. Stored jobs keep their stored shape

- **Lesson:** "Remove the config key to revert" holds for new jobs only. The shape of a stored job follows the marker stored with it.
- **Why:** An audit comment built from the stored job record once showed text where the result endpoint returns a list (Cases EO and BM). A reader who trusted it could have been misled about the result.
- **Control (habit, template):** Say the revert limit in words in the message; for shape-changing tickets read the result through the API, not from the stored record; correct a wrong comment with a new one. Ask the owner the stored-jobs question (Case EQ).
- **Evidence:** Package "Contract Changes and Stakeholder Communication", page "5. Mechanics: How a List Field Reaches the Consumer", takeaway 3; page "8. Case Studies: Contract and Communication Cases", takeaways 3 and 4 (Cases EQ, EO and BM).
- **Perspective:** P, S, E.

## L15. The stored original is the evidence; the reporter's copy is a lead

- **Lesson:** Fetch the stored original and compare it with what the reporter sent. Capture the trace and the job identifier the day the report arrives.
- **Why:** The wrong job identifier from a reporter (Case H), an edited screenshot (Case AW) and an expired job record (Case AX) each changed what the evidence could show: the stored original decided in Case AW, and in Case AX the record had expired and a rerun on UAT was needed. Expiry has no documented period.
- **Control (habit, template):** An intake note with the job identifier, the environment, the trace saved, and the original's name, size and hash. These values stay in local notes, not in chat or tickets.
- **Evidence:** Package "Observability and Incident Triage", page "1. Why Triage Takes Days When It Should Take Minutes", takeaways 4 and 5; Package "BU Bugfix Workflow", page "3. The Ticket Lifecycle", steps 1 and 2 ("Trace first", "Always download the original document"); Cases H, AW and AX.
- **Perspective:** P, S, N.

## L16. "Not identified" is an acceptable entry; an unproven cause is not

- **Lesson:** When the cause is unknown, write "not identified" and list what was checked. Do not write "flaky", "model drift" or "not our fault" without proof.
- **Why:** A closed ticket failed again with the same image, configuration and input and the cause was never found (Case AO). A guess would have hidden the open question.
- **Control (template, review):** A report template with a line for the bucket and its evidence, where "unknown" is allowed beside the list of checks; words such as "flaky" are banned without proof. Keep the parity proof.
- **Evidence:** Package "Config and Release Governance", page "8. Case Studies: Surprises We Met on the Way to Production", takeaway 5 (Case AO); Package "Observability and Incident Triage", page "2. Core Idea: Evidence Before Theory", takeaway 5, and page "10. Minimum Version You Can Adopt Tomorrow", takeaway 3; Package "Contract Changes and Stakeholder Communication", page "8. Case Studies: Contract and Communication Cases", takeaway 5; Package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 28.
- **Perspective:** P, A, D.

## L17. Stopping is an outcome

- **Lesson:** A negative result, written with its numbers and sent to the owner, is a finished piece of work. "Ship nothing" can be right.
- **Why:** Handwriting that no single-field change could beat the human baseline was stopped by decision (Case D). A value that did not reproduce on the current build shipped nothing (Case E). A prepared fix for a misread year shipped nothing when a newer model removed the problem (Case L).
- **Control (script, template):** Stop by rule. The onboarding package reads the rule from the code: the newest exact accuracy strictly above 95 percent, or at least 4 records where the last three each gain strictly under 2 points (a negative delta counts as low) and come from three different approach categories. A stop that depends on the reading needs a written reason. The escalation loop has a separate limit of at most 3 rounds; do not confuse the two.
- **Evidence:** Package "Form and Country Onboarding", page "6. Iteration, Journals and the Stop Rule"; Package "Extraction Pipeline Patterns", page "1. Why Tuning an Extractor Goes Wrong", takeaway 5, page "2. Core Idea: Pull the Cheapest Lever First and Measure Every Document", takeaway 5, and page "7. The Escalation Loop: Seeing What the Model Sees", takeaway 5; Package "BU Bugfix Workflow", page "4. Stopping Repeat Bugs and BU Blame", section "Negative results are results"; Cases D, E and L.
- **Perspective:** E, D, P, N.

## L18. Notes age faster than code

- **Lesson:** When a note and the code disagree, the code wins and the note gets fixed. Treat any note that names a "current" model or state as a lead.
- **Why:** Memory notes sit outside the repository checks: they are not versioned with the code, linted or reviewed, and one held a credential that the lessons file says it does not record (Case BQ). Notes disagreed with the code, and the code was right (Case AT).
- **Control (habit, review):** Before relying on an earlier ticket's note or a status page, re-read the current config or code; triage notes into reviewed docs and purge the source. This card leans on Note-class evidence (it rests on written notes), as defined on page 7 of the harness package.
- **Evidence:** Package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lessons 23 and 24; Package "Model, Cost and Latency Playbook", page "3. The Model Roles in the Pipeline", takeaway 5; Cases AT and BQ.
- **Perspective:** P, N, A, E, S.

## Key takeaways

1. Ask which judge is complaining before you ask for a fix; the document and the consumer can disagree.
2. Consumer-facing choices get written options, a recorded decision and a name; a default is labelled a default.
3. Every message says DEV, UAT and PROD separately, contains no values and claims no approval it does not have.
4. Capture the job and the stored original the day the report arrives; "not identified" beats a guess.
5. A stopped ticket with its numbers and a note for the owner is finished work.

---

Related: [[3. Lessons for Directors, Managers and Auditors]] | [[5. Lessons for AI Engineers]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix E: Decision Checklists]]

Navigation: Previous: [[3. Lessons for Directors, Managers and Auditors]] | [[Home]] | Next: [[5. Lessons for AI Engineers]]
