# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a user asks to plan a lever, record a hint attempt, log a probe round, list per-document regressions, write a lever verdict or work out which layer owns a symptom. Fill every `<placeholder>`. Never invent a value: a number that comes from a measured run is marked `[MEASURED]`, a limit that comes from a repository gate is marked `[ENGINEERING GATE]`, a choice that only the owner can make is marked `[OWNER]`, and an invented example is marked `[ILLUSTRATIVE]`. A template filled with illustrative numbers is a demonstration, not a decision. Never put document values, job ids, ticket ids, customer names, account ids, host names or secrets into a filled template; field names, counts, document codes (D001, D002 ...), layout letters and hashes are fine. The simulator effect sizes (Chapter 9) are invented and must never be copied into a filled template as evidence. Rules for gates and stops are in [[Appendix E: Lever Decision Rules]]; rule types are in [[Appendix D: Post-Processing Rule Catalogue]].

---

## How to use the templates

| Tag | Meaning | Who may fill it |
|---|---|---|
| `[MEASURED]` | A number computed from a run, with its counts and the session it came from | The AI engineer or QA, with the denominator printed |
| `[ENGINEERING GATE]` | A limit written in the BU Bugfix procedure (the agent file) or in a project's gate block | Copy it from [[Appendix E: Lever Decision Rules]]; do not edit it |
| `[OWNER]` | A decision that belongs to the workflow or form owner: an accepted trade-off, a model change, a consumer-facing choice | The named owner. Leave empty until given |
| `[ILLUSTRATIVE]` | An invented value that shows how a template is filled | Anyone, but never use it as evidence |
| `<placeholder>` | Text to replace | The author |

Order of work: worksheet (6) names the owning layer, the lever plan (1) fixes the order and the stop rule, the hint record (2) and rule change record (7) describe each change, the probe round log (3) records the escalation loop, the regression table (4) and the verdict (5) close the change. The negative result record (8) is the other way to close it.

Keep filled templates next to the ticket or the experiment notes, not in a shared prompt or in a public page. Local notes may hold counts and hashes; they never hold document values.

## 1. Lever plan

Write it before the first change, show it to the owner, and update it when a lever fails. One plan per field or per symptom.

```markdown
# Lever plan: <form>, field <fieldName>

Prepared by: <name>      Date: <YYYY-MM-DD>      Version: <n>
Status: DRAFT until the owner has seen the stop rule.
Symptom (one sentence, no values): <e.g. "the field is empty with HIGH confidence on one layout">
Owning layer (worksheet 6): <hint | rule | crop | second lane | model | merge or contract (code) | data | out of scope>
Track: <accuracy | contract | defect>
Dataset version and ground-truth hash: <dataset:version, gt hash>     Documents run: <n of N>, with a target value: <k>
Free checks done (logs, config diff against the deployed one, is the image the right one, one-document smoke): <yes/no, one line each>

## Levers, cheapest first

| # | Lever | Tried? | Entry condition met? | Planned change (one thing) | Blast radius | Undo | Result |
|---|---|---|---|---|---|---|---|
| 1 | Hint or prompt | <yes/no> | <why now> | <one change, general wording> | <whole prompt | one crop> | config push | <pending> |
| 2 | Postprocess rule | | | <rule type, fields, lanes, validators> | <named fields> | config push | |
| 3 | Crop, region, DPI | | | <one edge, one margin or one DPI> | <that region> | config push | |
| 4 | Second lane | | | <fields in `secondary_override_fields`, crop, its own rules> | <override fields only> | remove two keys | |
| 5 | Model or effort | | | <needs owner approval> | every field of the lane | config push | |
| 6 | Code | | | <merge, contract, new rule type> | every form on the path | revert and redeploy | |

## Experiment

| Item | Value |
|---|---|
| Baseline and candidate | <same dataset version, same session, interleaved> |
| First pass | 1 baseline + 1 candidate [ENGINEERING GATE: staged, never 3 + 3 automatically] |
| Extra repeats | 3 + 3 in total, only if the first pass improves and was audited |
| Gates | <list from Appendix E; name any that cannot be checked> |
| Per-document list | required before any PASS |
| A/A or spread of baseline repeats used as noise | <yes/no, from which runs> |

## Stop rule (written before the first run)

- Escalation loop only after: Lane B (second lane), higher DPI and two hint attempts have failed. At most 3 rounds, user told at the start of each.
- Stop after the first pass if it shows no improvement or an obvious gate failure.
- Stop when the cause lies outside wording (merge, validator, a different model): negative result, ask the owner.
- Stop and ask list of Appendix E applies.

## Decisions needed from the owner

| Question | Options | Recommendation | Answer [OWNER] | Date |
|---|---|---|---|---|
| <consumer-facing or trade-off question> | <a, b> | <x, why> | | |

Approval to run: <name, date>      Open items: <list>
```

Rules of use: one change per variant; a variant that changes two things is split. If the plan says "hint" and the symptom table (Chapter 2) says "crop miss", resolve the conflict before running.

## 2. Hint record with hash

One record per hint attempt, kept in a local note or file next to the hint text. A tried-and-failed wording must be findable so that it is not tried again. The hint text itself lives in a file; the record holds the hash, not the text. Hints use general wording and name no real characters, names or digits from a real document.

```markdown
# Hint record: <form>, <fieldName>, attempt <n>

Date and session: <YYYY-MM-DD, session label>      Author: <name>
Where the hint lives: <profile id, segment id or "whole-page user prompt", field key>
Hint file: <path of the scratch file>      SHA-256 of the file: <64 hex>   (compute: shasum -a 256 <file>)
Previous hint hash (the baseline in this session): <64 hex or "no hint">
Change made, in one sentence: <e.g. "added a null branch: 'if no year is written, return nothing'">

## Checks before any run

| Check | Result |
|---|---|
| General wording: no characters, names or digits from the reported document | <yes/no> |
| One change only compared with the previous hash | <yes/no> |
| Consistent with the schema description of the field (same wording, same format) | <yes/no> |
| Consistent with the other sentences of the same hint and the system prompt (no step the crop cannot satisfy) | <yes/no> |
| A defined answer for blank: what to return when nothing is written | <yes/no> |
| The hint states where, not only what (positional) when the layout varies | <yes/no/n.a.> |
| Hint residue from an earlier fix reviewed (old steps that now conflict) | <yes/no> |
| Where it will be judged: Lane A whole page (every field moves) or a crop (only that crop) | <which> |

## Outcome (fill after the runs, same session as the baseline)

| Arm | Runs | Exact | Failure classes | Notes |
|---|---|---|---|---|
| Baseline hash <first 8 hex> | <n> | <k> | <class counts> | [MEASURED] |
| This hint <first 8 hex> | <n> | <k> | <class counts> | [MEASURED] |

Verdict: <dropped | candidate for the audit>      Reason: <one sentence>
Never edit this hint file after the first run. A new wording is a new record with a new hash.
```

Rules of use: a hint judged on one run is a lottery ticket. Judge on a repeated probe, in one session, back to back with its baseline. Appending one sentence to a winning hint is a new attempt, not an edit.

## 3. Probe round log

One log per escalation loop, one block per round. The loop is described in Chapter 7. The log holds counts, classes and hashes, never values from the raw file. The raw file stays local, outside the workspace repository, and is never pasted.

```markdown
# Probe round log: <form>, <fieldName>, profile <profile id>

Opened by: <name>      Date: <YYYY-MM-DD>      Trigger met: <Lane B + higher DPI + two hint attempts, each failed: yes/no>
Told the user at the start of each round: <round 1 yes/no, round 2 ..., round 3 ...>
Reported document: <code>      Release documents used: <D0xx, D0xx, D0xx, D0xx, D0xx>
Expected value confirmed by: <owner name or "owner rule">  (a probe never freezes ground truth)

## Round <n> of at most 3

| Step | Entry |
|---|---|
| 1. View | Arms: control and diagnostic, runs per arm: <n, at least 8>. Failure class of the control arm: <exact / whitespace_only / dropped_chars / extra_chars / substituted / empty / mixed>. Observer effect flag: <true/false, Fisher p>. Control stability: <as shown in the summary> |
| Hypothesis (no values) | <e.g. "the characters are listed correctly; the loss happens when the name is assembled"> |
| 2. Adjust | Hint attempt id: <n>      Hint SHA-256: <64 hex>      One change: <sentence> |
| 3. Predict without the field | Control arm only, scratch copy of the profile with the new hint under a new profile id; one batch of <8> runs on the reported document. Baseline in the same session: <k/n>. This hint: <k/n>. Clearly better? <yes/no> |
| Elapsed | <minutes>. A run with no result after about three times the normal time is killed |
| Decision | <drop and go to round n+1 | audit and extras> |
| 4. Audit (only if improved) | Raw outputs of the improved runs read: <real gain, not empty or shifted: yes/no>. Hint reviewed for document-specific wording and for conflicts: <yes/no>. Expected regressions written down: <list of document codes or fields> |
| 4b. Extra runs (only after the audit) | Reported document: <k/16>. Release documents: <table below> |
| 5. Repeat or stop | <back to step 1 with the new hint | stop: negative result | candidate for the normal plan> |

### Release documents, round <n> [MEASURED]

| Document | Layout | Baseline (k/8) | This hint (k/8) | Failure class if worse | Regression? |
|---|---|---|---|---|---|
| D0xx | <A/B/C> | | | | |

## Closing entry

Rounds used: <n of 3>      Outcome: <candidate | negative result>      Cause outside wording? <merge | validator | model | none>
Question for the owner: <keep as a known failure with LOW | change lever | ask about a model change>      Answer [OWNER]: <...>
A probe pass is a hypothesis, not a fix: any shipped change still needs the plan, the frozen-dataset A/B, the gates and the case pack.
```

Rules of use: the diagnostic field changes behaviour, so say in the log that the hypothesis says where to look and does not prove what the control run does. A candidate and its baseline are comparable only in the same session. A pass on the reported document with a regressing release document is not effective.

## 4. Per-document regression table

Fill this before any PASS verdict, even when the aggregate improved. List every document where the target field got worse and every document where it got better. Document codes only.

```markdown
# Per-document regression table: <form>, target <fieldName>

Baseline runs: <n>      Candidate runs: <n>      Same dataset version: <dataset:version>      Same session: <yes/no>

| Document | Layout | Baseline correct (of n) | Candidate correct (of n) | Change | Class of the difference | Other fields on this document that moved | Decision |
|---|---|---|---|---|---|---|---|
| D001 | A | <k> | <k> | <better / worse / same> | <whitespace_only / dropped / substituted / extra / empty> | <field names> | <accepted by owner, fix, investigate> |

Totals [MEASURED]: better <n>, worse <n>, same <n>.      Documents worse in every candidate run and right in every baseline run: <list>
Blank-expected cells that became non-empty (false positives): <n, field names>
Empty versus wrong cross-tab by layout: <layout A: empty n, wrong n; layout B: ...>
Spread of the baseline repeats for the target field: <min to max>      Candidate band: <min to max>
```

Filled example `[ILLUSTRATIVE]` (invented numbers; the aggregate improved and one document paid for it):

| Document | Layout | Baseline correct (of 3) | Candidate correct (of 3) | Change | Class | Decision |
|---|---|---|---|---|---|---|
| D007 | A | 0 | 3 | better | empty | none |
| D011 | A | 1 | 3 | better | substituted | none |
| D019 | B | 3 | 0 | worse | empty | name it in the verdict; ask the owner |
| D023 | C | 3 | 3 | same | | none |

Totals `[ILLUSTRATIVE]`: better 2, worse 1. The aggregate of this table is positive and still not a PASS until D019 is explained or accepted in writing.

Rules of use: a document that was right in every baseline repeat and is wrong in every candidate repeat is a regression, not noise. One regression is "look at it"; two or more is a failed per-document gate unless the owner accepts them in writing. An accepted regression is a recorded decision with its numbers, repeated in the PR description and in the message to the reporter, in calm factual wording.

## 5. Lever verdict

One verdict per variant, after the first pass or after 3 + 3. The verdict names what it does not prove.

```markdown
# Lever verdict: <form>, <fieldName>, variant <name>

Date: <YYYY-MM-DD>      Author: <name>      Reviewer: <name>
Variant: <what changed, one sentence, one thing>      Lever: <1 hint | 2 rule | 3 crop | 4 second lane | 5 model | 6 code>
Pass of the staged protocol: <first pass 1 + 1 | 3 + 3>      Sessions: <same session, interleaved: yes/no>
Dataset version and ground-truth hash: <...>      BU or case pack rerun separately: <yes/no, n cases>

## Result in the reading order of the procedure

| Order | Question | Baseline (worst run) | Candidate | Gate | Result |
|---|---|---|---|---|---|
| 1 | Target field: accuracy, recall, blank false positives, HIGH precision and coverage, per-document flips | <x> | <x> | target recall not lost; blank false positives not higher | <ok / fail / not checked> |
| 2 | Whole form: canonical accuracy, escaped HIGH-wrong | <x> | <x> | accuracy and HIGH precision not lower; overall delta at least -0.2 points; escaped HIGH-wrong not higher | |
| 3 | Collateral against the spread of the baseline repeats | <band> | <band> | regressions within noise | |
| 4 | HIGH coverage | <x> | <x> | drop at most 2 points | |
| 5 | Latency mean and p95, retries, failures | <x> | <x> | p95 at most +25 percent; retries at most 5 percent; no failed documents | |
| 6 | Case pack (earlier cases of this form, confirmed fields) | | | no promoted case worse | |

## Verdict

Outcome: <PASS | FAIL | INCONCLUSIVE | STOP after first pass (negative result)>
Named regressions (document code, class): <list, or "none">      Accepted by owner in writing: <yes/no, decision id>
What this does NOT prove: <e.g. "only 2 documents carry a value for this field, so recall is not proven"; "latency of a local run is not comparable with production">
A PASS is not approval for DEV, UAT or production.

Next lever or next step: <...>
```

Reading the outcomes: PASS means every gate that could be checked passed and every regression is named or accepted. FAIL means a gate failed: choose the next lever, or the owner accepts the trade-off in writing. INCONCLUSIVE means measure more, not ship. A first pass of 1 + 1 can only screen: it never gives PASS or FAIL on its own.

## 6. Symptom-to-layer worksheet

Fill it before choosing a lever. It forces the questions that decide the layer: where the value is lost, and whether the right characters ever existed.

```markdown
# Symptom-to-layer worksheet: <form>, field <fieldName>

Observed by: <name>      Date: <YYYY-MM-DD>      Source of the report: <BU report | our run | review>

## 1. What exactly is wrong (no values)

| Question | Answer |
|---|---|
| Is the field empty, wrong, or right but in the wrong shape? | <empty / wrong characters / wrong format / wrong type> |
| Which class (probe vocabulary): exact, empty, whitespace_only, dropped_chars, extra_chars, substituted, mixed? | <class> |
| Confidence on the wrong cell: HIGH or LOW? | <HIGH = both readers agree on the wrong value | LOW = they disagree> |
| Is the image the one the report describes, and does the form really have this field? | <yes/no; if no: data or scope, stop and ask> |
| Does it happen on every layout variant or only one? | <layouts affected> |
| Is the wrong value random across runs (scatter) or the same each time (cluster)? | <scatter / cluster> |

## 2. Where is the value lost? (use the traces, not a guess)

| Stage | Value correct here? | How I know |
|---|---|---|
| Lane A raw output | <yes/no> | <lane output in the job metadata or a local run> |
| Lane A after its own rules | <yes/no> | |
| Lane B raw output (if a second lane exists) | <yes/no/n.a.> | |
| Lane B after its own rules | <yes/no/n.a.> | |
| After the merge (Lane B replaces Lane A for override fields, null included, except failed crops) | <yes/no> | |
| Validator reading after the same bundle's rules | <yes/no> | |
| Final response shape | <yes/no> | |

First stage where it is wrong: <stage>

## 3. Decision

| First wrong stage | Likely owner | First lever |
|---|---|---|
| Lane A raw, right characters in the wrong format | Postprocess | Rule (lever 2) |
| Lane A raw, characters wrong, empty only on one layout, or a crop lacks the region | Crop | Move an edge or add DPI; check every layout (lever 3) |
| Lane A raw, characters wrong, a hard mark or stroke | Resolution or second lane | Lever 3 or 4 |
| Lane A raw, wrong place or wrong field | Hint | Positional hint (lever 1) |
| Lane B right, merge wrong | Merge (code) | Lever 6, tests first |
| Raw right, the rule made it wrong | Rule | Fix or remove the rule (lever 2) |
| Primary right, validator wrong | Validator or model | Validator model, with staged repeats (lever 5) |
| Everything right, consumer needs another shape | Contract | API boundary behind a config key (lever 6) |
| Handwriting misread after crop, DPI and two hints | Model limit | Escalation loop, then stop and ask |
| Report does not match the image, or ground truth wrong | Data or scope | Stop and ask |

Chosen bucket: <bucket>      First lever: <number and name>      Confidence in this diagnosis: <high / low, and what would change it>
```

Rules of use: "empty with HIGH confidence" means look at the crop and the merge first. A cluster of empty reads on one layout is a crop signature; a scatter of wrong reads is a perception signature. If the first wrong stage is "after the merge", no hint can fix it.

## 7. Rule change record

Use it for every new or changed postprocess rule. A rule can create the problem it measures, so it needs more than a green run.

```markdown
# Rule change record: <form>, rule <type>

Date: <YYYY-MM-DD>      Author: <name>      Profile(s) edited: <profile ids>
Rule entry (JSON, no values copied from ground truth you have not confirmed): <type, fields, params>
Position in the list: <index>, after <rule>, before <rule>      Reason for the position: <rules run in order>

| Check | Result |
|---|---|
| Fields it targets, and whether `fields` is null (null means every key) | <list> |
| Lanes and validators that must carry the same rule (each lane and the validator run the rules of their own bundle before the merge) | <Lane A / Lane B / validator> |
| Does the rule read another field that an earlier or later rule changes? | <yes/no> |
| Pattern or parameter values copied from ground truth? Confirmed by the owner? | <no / yes, who> |
| Whole set run, every changed cell listed | <n cells changed, all expected: yes/no> |
| Blank-expected documents checked (false positives) | <n new non-empty cells> |
| Time-dependent or product-specific rule (uses today's date, a hard-coded field name)? | <yes/no> |
| Config only, or a new rule type (code, tests, build, deployment order)? | <config | code> |

Verdict: <ship | revise | drop>      Reviewer: <name>
```

## 8. Negative result record

Stopping is an outcome. Write it so that nobody repeats the work.

```markdown
# Negative result: <form>, <fieldName>

Date: <YYYY-MM-DD>      Author: <name>
Symptom and owning layer: <...>
Levers tried, in order, with the one-line result of each: <1 hint x<n>, 2 rule, 3 crop or DPI, 4 second lane, probe rounds <n of 3>, 5 model if allowed>
Hint hashes tried: <list of first 8 hex, in the order tried>
Why it stops: <3 rounds used | cause outside wording: merge, validator or model | first pass showed no improvement | gate failed: which>
What the evidence cannot say: <e.g. "one reported document; five release documents">
What the field does now: <stays LOW and goes to review | known failure | deferred to a verifier idea>
Question put to the owner and the answer [OWNER]: <keep as a known failure with LOW confidence | change lever | ask about a model change>
Where to look if the model family changes: <date, model, what to rerun first>
```

---

Related: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[5. Prompts and Hints: What Works and What Does Not]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[10. Minimum Version You Can Adopt Tomorrow]] | [[Appendix D: Post-Processing Rule Catalogue]] | [[Appendix E: Lever Decision Rules]]

Back to [[Home]]
