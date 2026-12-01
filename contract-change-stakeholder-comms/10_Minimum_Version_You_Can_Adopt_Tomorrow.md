# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Workshop: Paper Exercises]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need a new tool. You need six rules, a written options page, four recorded decisions and one honest sentence in every message. Do it by hand for a month, then decide what to automate."

## The six rules

1. **Compare first.** Before choosing a track, compare the stored value with the document. Right value, wrong shape is a contract case (page 3).
2. **Options before code.** Write two or three options with their blast radius, including who else reads the field (Cases EN, AQ).
3. **Shape at the boundary.** Prefer the API boundary behind a per-form switch; the pipeline keeps text (page 5).
4. **Four decisions, recorded.** `empty_value`, `type_change`, `stored_jobs`, `transition_field`, each with a decider; no answer means a default, written as a default (page 6).
5. **Read the real endpoint.** Prove the shape through the result endpoint, never from a local run or the stored record (Cases EO, EV).
6. **No claim without evidence.** Local is not approval; each environment has its own state; unknown stays "not identified" (page 7).

## The one-page change note

Copy this into the ticket or the case handoff before any code. A longer template is in [[Appendix A: Templates]].

| Line | Fill in |
|---|---|
| Symptom and track | One sentence, and the track |
| Value right? | Yes or no, compared with the stored original |
| Options | Two or three, with blast radius each |
| Chosen | Which one, and why the others were rejected |
| Decisions | Four keys, answer, decider |
| Readers of the field | Consumers, the scorer, any other service |
| Stored jobs | What they return after the change |
| Revert | What the revert does for new jobs and for stored jobs (Case EQ) |
| Known limit | The separator rule, or the equivalent for your heuristic (Case EP) |
| Messages | Jira comment, PM comment, BU message, manager email (drafts) and the notice |

## Seven things to do this week

| Who | Action |
|---|---|
| Everyone | Replace "approved" and "validated" in drafts with "local, not production approval" where it is true |
| AI engineer | Write the options page for the next contract ticket before touching code |
| AI engineer | Ask `stored_jobs` and `empty_value` explicitly, with a recommendation |
| QA | List every reader of a changed field, including the scorer (Case AQ) |
| PM or BU liaison | Agree who sends the consumer notice and on which date per environment (Case ET) |
| Director | Ask for one past type change and the record of who decided it |
| Auditor | Ask for one Jira comment, one decision record and the field-name page version before and after |

## The cheapest checks, in order of value

| Check | Cost (guidance, not measured) | Catches |
|---|---|---|
| Compare the stored value with the document | Minutes | Wrong track (Cases F, P) |
| Count the four decision keys in the plan | A minute | An unasked choice; the tool does not check it |
| Read the result endpoint for one real job | Minutes | A table built from the stored record (Case EO) |
| Write the revert sentence | A minute | The "remove the key" illusion (Case EQ) |
| Name the known limit in the notice | A minute | A surprised consumer (Case EP) |
| Say what is not proven | A minute | Overclaim (Case ES) |

## A month later: what to automate first

Guidance, not repository rules. A check that the four decision keys exist before the plan is approved (the tool only rejects an empty list today); a test that keeps the two copies of the separator expression equal (none was found at the time of writing); a script for the compare step that is not tied to one form. Do not automate the notice: it needs the owner.

## What this approach is not

- It is not a versioning system. The API schema does not pin the type of these fields, so there is no machine-readable contract; consumers learn the type from the documentation page.
- It is not an automatic notice. Nothing tells consumers; a person does.
- It does not revert stored jobs. Removing the switch changes new jobs only.
- It does not make the split exact. A heuristic splitter can cut an item that contains a separator.
- It does not prove the effect on consumers. No client breakage was measured; the series gives no numbers on it.
- It is not an approval process. People approve; the record shows what they approved.

## When this is overkill

| Situation | A lighter version |
|---|---|
| A field no consumer reads yet and no stored job exists | Options sentence and the revert sentence; skip the notice |
| A private test profile you created today | Prove the shape through the endpoint once |
| A pure accuracy fix with no change in shape or type | The accuracy track; none of the four decisions apply |

It is not overkill for a field that a consumer already parses, and never for a breaking type change on a shared environment.

## Key takeaways

1. Six rules and a one-page change note give most of the safety.
2. Compare the value with the document, then write options before code.
3. Four decisions, recorded with a decider; a default is written as a default.
4. Prove the shape through the real endpoint and say how stored jobs and revert behave.
5. Automate the checks only after doing them by hand; the notice stays with the owner.

---

Related: [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]] | [[6. Decisions to Record and Who Makes Them]] | [[7. The Message Set: Jira, PM, BU, Manager]] | [[Appendix A: Templates]]

Navigation: Previous: [[9. Workshop: Paper Exercises]] | [[Home]] | Next: [[Appendix A: Templates]]
