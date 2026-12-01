# 2. Core Idea: A Lesson Is a Control You Can Adopt

Navigation: Previous: [[1. How to Use This Anthology]] | [[Home]] | Next: [[3. Lessons for Directors, Managers and Auditors]]

---

**Time:** 5 minutes.
**Say this:** "A lesson that lives only in a note will be learned again. A lesson is finished when there is a control: a habit someone owns, a template with a blank to fill, a script that refuses, a hook that asks, or a review that looks. Put each lesson at the cheapest of these that can actually enforce it. If none can, write the lesson down and call it advice. Then everyone knows what is a wall and what is a sign."

## The idea

Every package in this series ends the same way: a story, a lesson, and a thing we now do or run. The anthology keeps only lessons that have the third part. A lesson without a control is a good sentence. A lesson with a control that nobody owns is a good sentence with a file next to it.

Two questions turn a lesson into a control.
1. What would have stopped the failure the day it happened?
2. What is the cheapest thing that stops it every time, not only when someone remembers?

## The five layers

The agent harness package describes nine layers for controlling an AI agent. This anthology uses five general layers that fit any team and any lesson. Each layer is a way to make the control happen.

| Layer | What it is | It can enforce | It cannot enforce | Example from the series |
|---|---|---|---|---|
| Habit | A person remembers to do a step | Nothing by itself; it works while people are careful | Anything under time pressure or on a new team member's first day | Re-enter the folder at the start of each terminal command (Package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 19) |
| Template | A form or record with blanks that must be filled | That the question is asked and the answer is written down | That the answer is true | The one-page push note that answers which commit, what is there now and how to go back (Package "Config and Release Governance", page "10. Minimum Version You Can Adopt Tomorrow") |
| Script | A program that checks or refuses | A defined condition: a copy equals its original, a record is consistent, a promotion scores its cells | Anything the script does not read; a pass speaks only about what it compares | The check on mirrored files (Package "Repository Architecture and Artifact Management", page "2. Core Idea: Every Artifact Has One Owner, One Home and One Checker", takeaways 3 and 4) |
| Hook | A script that runs automatically at a moment: before a tool call, at the end of a session, at commit time | An ask or a refusal at that moment without anyone remembering | Actions whose text it does not match; anything when the hook is not installed or fails open | Ask-before rules and the commit-time check (Package "AI Agent Harness Governance", page "5. Hooks, Approvals and Privacy Rules", takeaways 1 to 4) |
| Review | A second person looks, or the owner approves | A judgement that no script can make; a decision that belongs to a person | Anything the person is not shown; a review of a file does not prove what a database holds | A pull request reviews a file, not the state of the shared tables (Package "Config and Release Governance", page "1. Why Config Changes Hurt More Than Code Changes", takeaway 2) |

A sixth state is allowed: advice. When no layer can enforce a rule, write it down and label it advice. The agent harness package says an auditor can work with that, while a claim of full enforcement cannot be checked (page "2. Core Idea: Layers of Control and What Each One Can Enforce", takeaway 5).

## The principle: the cheapest layer that can enforce it

"Cheapest" means the least maintenance, the least judgement and the most certain behaviour. Start at the top of the question list; stop at the first yes.

1. Can the step be made impossible or automatic? Use a hook or a script.
2. Can a record refuse an inconsistent state? Use a script that validates the record.
3. Can the question be put in a form? Use a template.
4. Does the call need a person's judgement? Use a review, and say what the reviewer is shown.
5. None of the above? Use a habit, label it advice, and write down who owns it.

```mermaid
flowchart TD
  L["A lesson from a failure"] --> Q1{"Can a script or hook check it?"}
  Q1 -->|yes| S["Script or hook: refuses or asks"]
  Q1 -->|no| Q2{"Can a template force the question?"}
  Q2 -->|yes| T["Template: blank must be filled"]
  Q2 -->|no| Q3{"Does it need a person's judgement?"}
  Q3 -->|yes| R["Review: say what the reviewer sees"]
  Q3 -->|no| H["Habit: label it advice, name an owner"]
  S --> V["Test the control and name what it misses"]
  T --> V
  R --> V
  H --> V
```

Read the diagram from the top. The earlier a layer acts, the less it needs anyone to remember. The last box matters most: every control misses something, and the useful habit is to write down what.

## Three examples, three layers

| Lesson | Cheapest layer that worked | Why not a lower or higher one |
|---|---|---|
| A regression case scored zero fields, so it could never fail (Case C) | Script: the promotion tool refuses a confirmed field that the form's policy skips | A habit can be skipped; a template cannot see the policy |
| Pushing config from a feature branch changed live behaviour (Case AK) | Template first (three questions answered in writing), then a script or wrapper after a month of doing it by hand | The packages recommend starting with the note and automating later; in our reading (guidance), a hook needs a stable procedure first |
| Which commit, what is there now and how do I go back | Template, then review by the person who runs the production write | Production writes belong to the user, which is a review by design |

The pointers for these rows: Package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 30; Package "Config and Release Governance", page "10. Minimum Version You Can Adopt Tomorrow", takeaways 2 and 5, and page "2. Core Idea: Every Change Has a Source, a Gate and a Way Back", takeaways 2 and 4.

## Move up a layer when a rule is broken twice

A habit that is broken once is a reminder. A habit that is broken twice is a missing control. The repository architecture package says the same in its minimum version: add tooling when a rule is broken twice (Package "Repository Architecture and Artifact Management", page "10. Minimum Version You Can Adopt Tomorrow", takeaway 3). Moving up has a cost: a script has to be maintained, a hook can fail open, and a review costs a person's time. Move up only as far as the failure justifies.

## What this idea does not give you

- It does not make any layer complete. Every layer has a "cannot enforce" column, and the union of the columns is not empty.
- It does not say which layer the repository uses for a given rule today. Cards name the layer that fits; the source page says what is built.
- It is not a security boundary. A hook that matches text can be bypassed; the harness package says so, and keeps every hook rule in the agent text as well.
- For a small team or a one-off task, a written checklist and one reviewer may be all you need. Do not build a hook for a rule you have not yet broken.

## Key takeaways

1. A lesson is finished when a control exists and someone owns it; otherwise it is advice.
2. The five layers are habit, template, script, hook and review. Each has a "can enforce" and a "cannot enforce".
3. Choose the cheapest layer that can enforce the rule: script or hook, then template, then review, then habit.
4. Move up a layer when a rule is broken twice, and write down what each control misses.
5. If no layer can enforce a rule, label it advice. That is honest and auditable.

---

Related: [[1. How to Use This Anthology]] | [[3. Lessons for Directors, Managers and Auditors]] | [[Appendix A: Templates]] | [[Appendix D: Lesson Catalogue]]

Navigation: Previous: [[1. How to Use This Anthology]] | [[Home]] | Next: [[3. Lessons for Directors, Managers and Auditors]]
