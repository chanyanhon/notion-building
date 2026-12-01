# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: use the glossary to define terms and the FAQ to answer common questions. Do not invent definitions that are not here. Where a term is owned by another presentation, the entry says so. Numbers in answers are ILLUSTRATIVE unless the answer says they come from the repository.

---

## Glossary

| Term | Meaning |
|---|---|
| Ground truth (GT) | The reference labels a score is computed against. A two-row-header CSV: row one has labels, row two field keys, then one row per document. |
| Ground-truth version | A parent's ground truth plus an ordered list of change records. |
| Lineage ledger | The `lineage.json` file of a version: parent, status, change records. |
| Legacy version | An older version with no ledger. Read-only history. |
| Draft / frozen | A draft can still change. A frozen version pins its ground-truth hash and change-list hash and is never edited. |
| Newest frozen version | The last frozen descendant of a pinned version in the parent chain. Drafts and unrelated branches do not count. |
| Pin | The statement `<dataset>:<version>` in a plan. The tooling checks it against the chain. |
| Change record | One recorded change: ticket, trigger, decision, field, operation, exact count, confirmation, reason. |
| Operation (`op`) | The kind of change: `set_if_blank`, `replace_exact`, `drop_column`, `add_column`, `fill_from_file`, `replace_from_file`, `keep_documents`. |
| Confirmation | Who stands behind a change: `bu`, `owner_rule` or `pipeline_probe`. Only the first two can freeze a version. |
| Public value field | A field whose values may appear in the ledger. Customer-data fields may not. |
| Source file | A git-ignored two-row-header CSV used by `fill_from_file` and `replace_from_file`. The ledger keeps its name, hash and cell count, never its values. |
| Identity (of a number) | Dataset version, ground-truth hash, scope, code, configuration, comparator, repeats and metric definition that produced it. |
| Identity line | The one-line form of the identity that sits next to a figure (page 2). Series guidance, not a tool output. |
| BU reported case | A document and the field values a business unit confirmed, kept next to the frozen benchmark. |
| Scope | The list of confirmed fields of a BU case. Only those cells are scored. Stored in `ground_truth_scope.json`. |
| Snapshot | A frozen manifest of BU cases (references and hashes, no data) with a `set_hash`. |
| Promotion | Adding a BU case to the regression pack. |
| Tuned-on | A BU case that drove the fix. It is reported separately, because it inflates the score. |
| Evaluation policy | Per-form rules for scoring: the skip list, the name and middle-dot fields, the fuzzy thresholds, the plugin. |
| Skip list (`gt_skip_columns`) | Columns the policy never scores. A skipped confirmed field cannot catch a regression. |
| Canonical match | Equal after the form's conventions (Unicode form, dates, middle dot, name whitespace). The decision metric in experiments. |
| Exact match | Byte-for-byte equality. A diagnostic. |
| Normalised match | Equal after NFKC and trimming in the experiment scorer. A diagnostic there; a HIGH tier in the deployed service, where the rule is wider (package "Confidence and Review Economics"). |
| Fuzzy match | Token-sort similarity at or above the policy threshold. A near miss, never "correct". |
| Experiment scorer | The comparison used in experiments: canonical decides correctness; exact or canonical gives HIGH in the confidence scorer. |
| Service comparator | The comparison in the deployed service: exact, canonical or normalised gives HIGH; fuzzy or no match gives LOW. |
| Micro / macro | Micro pools all cells. Macro averages per document. |
| HIGH / LOW | Confidence labels from comparing the extraction with an independent validator. A routing signal, not a correctness claim. |
| Escaped HIGH-wrong | A cell labelled HIGH that is wrong. Quote its denominator (all rows or HIGH rows). |
| LOW false positive rate | Share of LOW cells that were correct (`confidence.low_false_positive_rate`, denominator: LOW rows). |
| Blank false positive | The ground truth is blank and the pipeline output a value. |
| Baseline / candidate | The current configuration, and the one change under test. |
| Repeat | One run of the same configuration over the same documents. |
| Staged repeats | One baseline and one candidate first; the extra two each only after an improvement and a passed audit. |
| Worst baseline | The weakest baseline repeat for a metric. Candidates are compared with it. |
| Spread (noise floor) | Max minus min of a metric across baseline repeats. |
| A/A control | A run where the candidate should change nothing, used to measure the noise band. |
| Noise band | The range of values a metric takes without any real change. |
| Consistent regression | A cell right in every baseline repeat and wrong in every candidate repeat (for example 3 of 3 to 0 of 3). |
| Watch list | Cells that got worse by majority but not in every repeat. Reported, not gated. |
| Execution contract | The conditions that change results: parallelism, document concurrency, timeout, retries, provider route, image detail, temperature, reasoning effort. |
| `NOT_COMPARABLE` / `UNAVAILABLE` | Comparability verdicts: all checks present and one differs, or at least one check is missing. Neither is a pass. |
| Parity | Reproducing a reported value on the deployed configuration with the original document. |
| Probe | A small diagnostic experiment (several runs on one document) used to form a hypothesis. |
| Evidence class | The label of how far evidence reaches (for example local evaluation or a configured environment snapshot). None is a production approval. |

## FAQ

### Why compare with the worst baseline and not the average?
The average hides a bad baseline run, which makes a candidate look better than it is. The worst baseline is a stricter bar that is easy to explain. Because the worst of three runs is itself noisy, the regression gate also allows the baseline's own spread.

### Why only three repeats?
Three are enough to see a spread, take a majority and spot a consistent regression. They are not enough to estimate a variance well. The gates are guardrails; the final call uses named documents and judgement.

### Why not a t-test or a significance test?
There are few repeats, many correlated cells and a small number of documents. A p-value would look more precise than the data allows. The protocol uses effect size, named documents and measured noise, and an exact test (Fisher) only when the sample is one document with many runs.

### What about multiple comparisons?
With hundreds of cells some flip by chance. A majority-only flip therefore goes to a watch list, and only a consistent regression fails the gate.

### Why must baseline and candidate run in the same session?
Results drift. In one case from the form notes the same hint scored 15 of 16 and later 6 of 16 on one document (Case HN, page 6). Running the arms back to back and interleaved spreads that drift over both.

### Why does a ground-truth change need an exact cell count?
It catches a pattern that matched more or fewer rows than intended. If the count differs, the build stops.

### Why is the pipeline's own output not allowed to freeze ground truth?
Then the system would be scored against itself. A probe can suggest a value, but a business reply or an explicit owner rule must confirm it. The tool refuses to freeze a version that holds a `pipeline_probe` confirmation.

### When do I make a new version and when do I promote a case?
One document of one ticket goes to the BU pack. A label that is wrong or stale on many documents becomes a new ground-truth version.

### What if the BU never confirms the value?
Record an explicit owner rule as a decision, mark the value as derived, and say so in every report. Never fill a value from the pipeline output alone.

### Why is the file written with a byte-order mark?
So spreadsheet software opens Japanese text correctly. Readers use `utf-8-sig`, and `verify` fails without the mark.

### Can I compare latency between two runs?
Only if the execution contract is identical. Otherwise the answer is "not comparable". Document concurrency above 1 is load evidence, not a baseline.

### What does "one document is 8 points" mean?
With 12 marked documents, one document is one twelfth, about 8 points. Small sets move in large steps, so report counts next to rates.

### Is a passing gate a production approval?
No. It is local evidence. Production needs its own verification.

### Do exact, canonical and normalised matches all count as correct?
It depends on the comparator. In experiment scoring and in ground-truth correctness the canonical match decides, and exact and normalised are diagnostics. The deployed service treats exact, canonical and normalised as agreement (HIGH). Say which comparator produced a label (page 7).

### Why does the metric list have a "LOW false positive rate"?
It tells how much review work was wasted: the share of LOW cells that were actually correct. Its denominator is the LOW rows, so quote the LOW count next to it.

### What is the difference between `NOT_COMPARABLE` and `UNAVAILABLE`?
`NOT_COMPARABLE` means every identity check is present and at least one differs: the numbers measure different things. `UNAVAILABLE` means at least one check is missing, so we cannot tell. When both apply, `UNAVAILABLE` wins.

### Why must the A/A control exist if I already have three baseline repeats?
Repeats give the spread of the baseline. An A/A control shows whether a wording edit alone moves the metric. In one case, rewording an unrelated row moved escaped HIGH-wrong from 12 to 13 up to 14 to 17 (Case AB, page 7).

### How do I know my newest dataset version is really the newest?
Read the chain with `dataset_version.py list` and take the last frozen descendant of your pin. Then record the owner's choice. `case.py plan --dataset-version` warns, and `case.py validate` fails when a newer frozen version exists and no `dataset_version` decision is recorded.

### Does the pin check prove the right version was chosen?
No. It proves that a decision with the key `dataset_version` exists, not what it chose. A pin with dataset and version swapped still parses but finds no successors, so the check goes blind; so does a pin to a dataset without a ledger. Check the format `<dataset>:<version>` by eye.

### Can I use a value from a customer document as a ledger value?
Not unless the field is on the public allow-list. Customer-data columns are added with `add_column` and filled with `fill_from_file`; the ledger keeps the file name, hash and cell count.

### What if a confirmed BU field is in the policy skip list?
The promotion tool refuses it (with `--fields`), and the ledger refuses a change to it. Ask the owner whether the skip list may change, because that also changes the scoring of the frozen release (Case C).

### How do I handle a document that two tickets report?
Promote each ticket with its own, different confirmed fields. The image is stored once, the document runs once and is counted once, and no field may be confirmed twice (Case HB).

### Where do I look for an older run before I rerun it?
In the tracking store, through the client or a ticket summary tool, using the ticket tag, the role tag and the dataset-version label. Scratch folders are cleaned and are not a source (Case HP).

### Which page owns the HIGH and LOW definitions?
The presentation "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" (pages 3 and 4). This presentation keeps the rules for governing and comparing the numbers, and page 5 only summarises the metrics.

---

Related: [[5. Metrics and Denominators]] | [[6. The Experiment Protocol]] | [[7. Comparators, Scorers and the Noise Rules]] | [[Appendix D: Metric Dictionary]] | [[Appendix E: Gate and Decision Rules]]

Back to [[Home]]
