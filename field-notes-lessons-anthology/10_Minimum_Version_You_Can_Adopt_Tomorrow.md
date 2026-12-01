# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Workshop: Decision Checklists in Practice]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need to adopt forty lessons. Adopt five habits: keep a register of the controls you choose, put an identity on every number, answer three questions before every push, collect evidence before you theorise, and say only what is proven. That is a sheet of paper and a review habit. Everything else in this anthology is what you add when one of the five fails, and the packages it points to show how."

## The principle

A lesson is worth keeping only when it becomes a control someone owns ([[2. Core Idea: A Lesson Is a Control You Can Adopt]]). Start with the cheapest layer, a habit or a template, and add a script or a hook when a rule has been broken twice. The source packages say the same: add tooling when a rule is broken twice, not before; add scripts, hooks and linters when a real failure points to a rule.

## The minimum, in five habits (guidance)

| # | Habit | What to do tomorrow | Why (lesson, case) | Time to set up (ILLUSTRATIVE) |
|---|---|---|---|---|
| 1 | Keep a control register | One table: lesson, control, layer (habit, template, script, hook, review), owner, review date. Label every rule that nothing enforces as advice | Layers differ in what they enforce; an auditor can work with a label (Case BH, Case BF) | 1 hour |
| 2 | Put an identity on every number | Next to each figure: dataset version, ground-truth hash, configuration, repeats, metric with denominator; otherwise "unverified". Different identity means "not comparable" | L28, L31 (Case C, Case W) | 1 hour |
| 3 | Ask three questions before every push | Which commit, what is there now, how do I go back. Backup before and after, a diff and a real job as proof | L05, L36 (Case AK, Case AJ) | 1 to 2 hours |
| 4 | Evidence before theory | Job id, environment, trace, original file with its hash, config snapshot, stored result; "unknown" with a list of checks beats a guess | L38 (Case Q, Case AO) | 1 hour |
| 5 | Say only what is proven | DEV, UAT and PROD stated separately; consumer-facing choices recorded with a decider; "not identified" is allowed; no values in any message | Packages on contract changes and on config releases (Case BK, Case ES) | 30 minutes |

The time column is a planning guess for a small team, not a measurement.

## A one-page starter

Copy this into a sheet (ILLUSTRATIVE entries, not recorded results).

```
control register (one row per adopted lesson)
lesson              control                     layer      owner   review date   enforced?
number identity     run record next to figure   template   <role>  <date>        advice
three push answers  one-page push note         template   <role>  <date>        advice
four artifacts      triage note                 template   <role>  <date>        advice
no keys in config   env vars + example file     habit      <role>  <date>        advice (manual)
```

Review each row after a month: keep, tighten, automate or drop. Write the decision and its owner.

## What to add next, in order

1. A checklist for the moment that hurts most in your team; page 9 and [[Appendix E: Decision Checklists]] have seven.
2. A script for the first rule that was broken twice: for example the refusal to compare runs with different ground-truth hashes.
3. A stop rule written before the first run, so that stopping is an outcome, not an argument.
4. A cold-start replay of your workflow by someone new, to find the steps that live only in memory.
5. A scheduled review of the register: stale rules and stale notes are findings.

## What this approach is not

- **Not new evidence.** The anthology selects and reorders lessons from other packages. If a cited page and this page disagree, the cited page wins.
- **Not a ranking or a benchmark.** Every lesson is "what we found on these forms, in this repository, at that time".
- **Not a security boundary or a compliance claim.** Most controls here are guard rails and habits; some are only advice, and the cards say so.
- **Not approval.** A checklist run, a smoke test or one document is not DEV, UAT or production approval; your release procedure still applies.
- **Not complete.** Page 8 lists lessons of the repository lessons file that no package covers yet.
- **Not a replacement for the source packages.** Counts differ by package (five habits, six, seven or eight rules); take the idea, not the number.

## When this is overkill

| Situation | What to do instead |
|---|---|
| A one-off script on a handful of documents, no consumer | Read the outputs yourself; keep the job id and the hash of the original |
| A solo prototype with no shared environment | Skip the register and the push note; keep the habit of verifying notes against code |
| A change that cannot affect a consumer or a shared store | One line in the commit message is enough |
| A team of one that deploys a few times a year | The three push questions on paper, one rehearsal of the way back |
| Documents with no personal or customer data and no downstream users | Keep the identity line on numbers; skip the privacy controls beyond keeping keys out of files |

The approach pays when several people share a pipeline, when a number or a config can move what others act on, and when someone other than you must trust the result. If none of those holds, keep the three things that cannot be rebuilt later: the identifier of what you ran, the hash of what went in, and the written reason for a decision.

## Key takeaways

1. Five habits are enough to start: a control register, an identity on every number, three questions before a push, evidence before theory, and only proven statements.
2. Choose the cheapest layer; add a script when a rule has been broken twice.
3. Label every rule that nothing enforces as advice; do not claim enforcement you do not have.
4. This is a map to controls, not new evidence, not a ranking and not approval.
5. For one-off work it is overkill: keep the identifier, the hash and the written reason.

---

Related: [[1. How to Use This Anthology]] | [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix A: Templates]] | [[Appendix E: Decision Checklists]]

Navigation: Previous: [[9. Workshop: Decision Checklists in Practice]] | [[Home]] | Next: [[Appendix A: Templates]]
