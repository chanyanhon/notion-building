# 2. Core Idea: Pull the Cheapest Lever First and Measure Every Document

Navigation: Previous: [[1. Why Tuning an Extractor Goes Wrong]] | [[Home]] | Next: [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]]

---

**Time:** 5 minutes.
**Say this:** "There are six levers. They are ordered by cost, by how many fields they touch, and by how hard they are to undo. You start at the top, you stop as soon as a lever works for every document, and you never judge a lever by the document that was reported. Then you stop by rule."

## The lever ladder

The order below is the order in the repository's bug-fix procedure (the agent file for BU bugs): prompt or hint, postprocess, crop or region or DPI, second lane, model or effort, code. Before any lever, run the free checks: read the logs, compare the deployed config with git, check that the job and the image really show the field the report describes, and run one document as a smoke test.

```mermaid
flowchart TD
  F["Free checks: logs, config diff, is the image the right one"] --> L1
  L1["1. Hint or prompt: one text, touches many fields"] --> L2
  L2["2. Postprocess rule: deterministic, format only"] --> L3
  L3["3. Crop, region or DPI: changes what the model sees"] --> L4
  L4["4. Second lane: separate reader for a few fields"] --> L5
  L5["5. Model or reasoning effort: affects every field"] --> L6
  L6["6. Code: merge, contract, new rule type"]
  L1 -.->|stop when it works for every document| S[Stop and verify]
  L2 -.-> S
  L3 -.-> S
  L4 -.-> S
  L5 -.-> S
  L6 -.-> S
```

The ladder is a default, not a law. If the symptom is clearly a format problem (a full-width bracket where half-width was wanted), go straight to the rule; do not first try a hint. The table below says which layer owns which symptom.

## What each lever costs

| # | Lever | Where it lives | Blast radius | Undo | Typical cost |
|---|---|---|---|---|---|
| 1 | Hint or prompt text | Bundled profile (`hints`, or the user prompt for whole-page profiles) | Whole-page prompt: every field of that call. Crop hint: only the crop's fields | Config push | Minutes to write; needs repeats to judge |
| 2 | Postprocess rule | Bundled profile (`postprocess_rules`) | Only the fields the rule names, in the lane or validator that holds the rule | Config push | Cheap, deterministic, no variance |
| 3 | Crop, region, DPI | Bundled profile (`layout`) | The fields of that region | Config push | Latency grows with each extra crop at higher DPI |
| 4 | Second lane | Feature config (`secondary_profile_id`, `secondary_override_fields`) plus a second profile | Only the override fields; every other field is untouched by construction | Remove two keys | Another model call per crop, run concurrently |
| 5 | Model or effort | Feature config or profile `runtime` | Every field of the form and of the lane | Config push | Needs owner approval and a full-set run |
| 6 | Code | Service repository | Every form that uses the code path | Revert and redeploy | PR, tests, deployment, then config |

Reading the table: lever 1 on a whole-page prompt looks cheap and has the widest radius. Lever 4 looks expensive and has the narrowest radius. "Cheapest" means cheapest to try and to undo with the least collateral, not the quickest to type.

## Which layer owns this symptom

| Symptom | Likely bucket | First lever to try |
|---|---|---|
| The right characters but a wrong format (width, brackets, spaces, a trailing mark) | Postprocess | Rule (lever 2) |
| Era text converted to a year wrongly, but the era marker was read | Postprocess | Era conversion rule (lever 2) |
| A mark or checkbox is read empty on one scan, correct on another | Resolution or crop | Crop at higher DPI (lever 3 or 4) |
| Empty value with HIGH confidence only on one layout variant | Crop miss | Move the band edge, check every layout (lever 3) |
| A value is right on the whole page and wrong after a second lane was added | Merge or crop | Check crop height first, then the merge rule (levers 3 and 6) |
| The field reads another field's content (right text, wrong place) | Hint | A positional hint (lever 1) |
| Two fields contradict each other by layout | Postprocess | A conditional rule that reads another field (lever 2) |
| The consumer needs a list or a different type, the value is right | Contract | Shape at the API boundary behind a config key (lever 6) |
| Handwriting is misread after crop, DPI and two hint attempts | Model limit | Escalation loop (page 7), then stop and ask |
| The report does not match the image or the form has no such field | Data or scope | Stop; ask the reporter or the owner |

## Measure every document

A lever is accepted on the evidence of every document in the set, not the reported one. The routine is:

1. Run a baseline and a candidate on the same frozen set, in the same time window, interleaved.
2. Read the target field first, then the whole form, then the other fields against the spread of repeated baselines.
3. List every document where the target field got worse, even if the average improved, and name it.
4. A regression that is accepted must be a written decision by the owner, not a silent drop.

Page 7 and Appendix E give the details; the gates and staged repeats are defined in "Trustworthy Evaluation: Ground Truth Governance and A/B Gates".

**Worked example (Case AG, one case).** A lever that returned both circled days on a table of days raised the correct reads on the main test from 12 or 13 to 19 of 21. The aggregate looked like a clear win. The per-document list showed one document with a different printed layout that had got worse, because its table sat at a different height than the crop assumed. The release went ahead with that regression accepted in writing. Without the list, nobody would have known which document paid for the gain.

## The stop rule

Do not tune forever. Three rules from the repository, in plain words:

- **Rounds.** The diagnostic loop on page 7 runs at most 3 rounds. The user is told at the start of each round. After 3 rounds, or earlier when the cause is outside wording (the merge, the validator, a different model), the result is recorded as a negative result and the user is asked what to do: keep it as a known failure with LOW confidence, change the lever, or ask the owner about a model change.
- **Staged repeats.** Run the baseline once and the candidate once first. If the first pass shows no improvement or an obvious gate failure, stop and go to the next lever. Only if it improves do you audit it and run the extra repeats (3 baseline plus 3 candidate). Never launch 3 plus 3 automatically.
- **Convergence for onboarding a form.** At the time of writing, form iteration stops when exact accuracy exceeds 95 percent, or when 3 consecutive iterations, each using a genuinely different approach, each gain less than 2 percentage points. Repeating the same approach twice does not advance the count.

## Why not start with the strongest lever?

A new model or a code change can fix more. It can also move every field and needs owner approval, a full-set run and a deployment. In one documented case a model swap fixed the reported document and regressed 7 of 13 release documents (Case B). In another, the same swap resolved a perception problem that nothing else touched. The ladder does not forbid lever 5. It says: do not skip levers 1 to 4 when they could work, and do not pull lever 5 without measuring every document.

## Key takeaways

1. Six levers, ordered by cost, blast radius and reversibility: hint, rule, crop, second lane, model, code.
2. "Cheapest" is not "fastest to type"; a hint on a shared prompt is cheap to write and wide in effect.
3. Use the symptom table to pick the owning layer before you touch anything.
4. Accept a lever only on every document, with every regression named and any accepted one written down.
5. Stop by rule: 3 rounds, staged repeats, and a written negative result.

---

Related: [[1. Why Tuning an Extractor Goes Wrong]] | [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[Appendix E: Lever Decision Rules]]

Navigation: Previous: [[1. Why Tuning an Extractor Goes Wrong]] | [[Home]] | Next: [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]]
