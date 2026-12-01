# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: use the glossary to define terms and the FAQ to answer the questions that an AI engineer, a PM or BU liaison, a QA engineer or auditor, an SRE or DevOps engineer, a director and a new engineer ask about choosing and changing models, their cost and their latency. Use the definitions as written; do not invent new ones. Where an answer says "at the time of writing", "ILLUSTRATIVE", "SIMULATION", "recorded", "as read from the code", "default" or "not recorded", keep that wording: the limit is part of the answer. The facts were checked against the repository on 2026-11-27 by reading code, configuration and notes; no live log and no vendor price list was read for this page. Models are written as class labels; real names are only in [[Appendix D: Model Role and Setting Catalogue]]. Never add document values, job ids, ticket ids, account ids, table, bucket or log-group names, host names, URLs or model rankings to an answer.

---

## Glossary

Terms are grouped. Within a group they are alphabetical.

### Roles and configuration

| Term | Meaning |
|---|---|
| AppConfig overlay | A remote configuration document that can set service settings (for example the default models and effort) at start-up. In the JP service it is only the last fallback after the profile and the feature configs. In the eKYC service it is the place where the model is set, and it is read once per warm container |
| Bbox detection | The model call that draws boxes on review images. One call per review segment, started speculatively before anyone knows whether a LOW cell exists. A bbox model in the reasoning family means the detection is not started |
| Class (model class) | A label of this series for a kind of model (Model class A, B, D, J ...), used instead of real names. The mapping is in Appendix D, "at the time of writing" |
| Classification | The model call that chooses the form type: one call per file, first page only for a PDF, a fallback class on any error or low confidence |
| Code change versus config change | Model id, effort, temperature, image detail, validator or bbox model and the classification model are config only. A new family prefix, a token budget, the retry rule and the limiter are code |
| `feature_role` | The label on every model call: `primary`, `secondary`, `primary_validator`, `secondary_validator`, `bbox_detection`, `classification` |
| Feature config | A configuration item per country and form (`general_genai_extraction`, `general_genai_confidence_validation`) that can override the profile's embedded feature block |
| Lane A, Lane B | Lane A is the main extraction of a profile. Lane B is an optional second profile that reads focused crops and replaces Lane A values for the fields it owns |
| Profile | The self-contained JSON of a form: runtime (model, effort, temperature, image detail), prompt, schema, rules, layout, hints and features. The git copy is the source; the deployed copy runs |
| Role | One of the six jobs a model does in the pipeline. The unit of a model decision |
| Role-fit | The idea of page 2: a model is chosen and judged for one role, not for a leaderboard |
| Secondary validator | The validator of Lane B: it reads the Lane B bundle again |
| Validator | The model that reads the same bundle again independently so that agreement can give HIGH. It makes as many calls as the lane it checks |

### Calling a model

| Term | Meaning |
|---|---|
| Completion budget | `max_completion_tokens` for a reasoning call: 8000 at low, 20000 at medium, 40000 at high. It covers hidden reasoning plus the answer |
| Default path (`gpt4`) | The path for any name that is not `gemini` and not in the reasoning prefix tuple: SDK structured parse, temperature sent, no effort. An unknown family lands here without a warning |
| Effort (`reasoning_effort`) | `low`, `medium` or `high`; sent only on the reasoning path. Any other value raises an error at construction |
| Family | One of three call paths decided by the lower-cased model name after the last `/`: `gemini`, `reasoning`, `gpt4` |
| `gemini` path | Effort never sent, temperature sent, JSON object output with the schema appended as a text hint; strict schema only when the call asks for it (bbox detection does) |
| Reasoning path | Strict `json_schema` output, effort and budget sent, temperature omitted; truncation raises an error |
| Reasoning prefix tuple | The list of name prefixes (eleven at the time of writing) that route a name to the reasoning path. Matching is `startswith` |
| Silent failure | A failure that raises no error: unknown family at default effort, truncation inside a segment, a stripped image, a fallback to the other lane, a stale config |
| Truncation | The provider stops with `finish_reason` `length`; the service raises an error, does not retry it, and the segment returns empty fields with an error string |

### Measuring a change

| Term | Meaning |
|---|---|
| A/A run | Two or more runs of the identical setup. Their spread is the noise band for judging a change |
| Arm | One variant in an experiment (baseline or candidate), run on the pinned frozen set |
| Baseline, worst baseline run | The reference setup. Gates are judged against the worst of its repeats, not the best or the mean |
| BU cases (bug-reported cases) | Documents reported by the business unit, kept as a separate frozen set; the matrix reruns the newest snapshot (`--bu-cases auto`) and scores only the confirmed fields |
| Canonical accuracy | The decision metric: accuracy with the canonical comparator against frozen ground truth. Exact, normalized and fuzzy are diagnostics |
| Escaped HIGH-wrong | A cell that is HIGH and wrong: two readers agreed on a wrong value. Gate: not higher |
| Four axes | Accuracy, stability, latency and cost |
| Frozen dataset | A dataset version that is immutable and pinned by hash; "newest" is chosen from the lineage, not by name or memory |
| HIGH, LOW | Binary confidence: exact, canonical or normalized agreement of two readers gives HIGH; fuzzy or none gives LOW |
| LOW rate | LOW / (HIGH + LOW) per form-field pair, always shown with the LOW count |
| Offline pairing | Pairing saved primary outputs with saved validator-only outputs to predict HIGH and LOW without new model calls. The committed part counts four cells (both correct, primary only, validator only, both wrong) and derives rescue rates, shared-error Jaccard and phi |
| Primary field count | The number of fields a primary produced per document; used to block an arm whose primary silently failed |
| Rescue rate | Of the cells where one reader is wrong, the share the other gets right |
| Staged repeats | Run 1 baseline and 1 candidate first; run the other 2 of each only after an audited improvement (3 + 3) |
| Stability | How many cells change value between repeats of the same setup (self-inconsistency) |
| Validator-only screening | Running the production validator call alone on frozen documents to score candidates cheaply. The scripts of the recorded study were scratch files, not repository tools |

### Latency, cost and evidence

| Term | Meaning |
|---|---|
| BLOCKED | A condition that is not scored (never zero): incomplete document, logical lane errors, identity hash drift, stripped images or truncation |
| Call count | Calls per document = extraction + Lane B + validators + secondary validators + bbox (+ retries). Derived from the structure; not recorded anywhere |
| Execution contract | What must match before latency is comparable. The guides list eight items; the matrix runner records four (`parallel`, `document_concurrency`, `request_timeout_s`, `max_retries`) |
| Harness only | A label for latency measured in the local harness over a shared proxy; the repository holds no production percentiles |
| ILLUSTRATIVE, SIMULATION | Marks of this series: ILLUSTRATIVE for an invented example figure, SIMULATION for any value in the demo |
| MODEL_CONFIRMED (also MIXED, OTHER_MODEL, NO_EVENTS) | Verdicts of the eKYC model check: events exist and all name the expected model; both appear; the expected one never appears; no events |
| NOT_COMPARABLE | Comparison status when an identity item is present on both sides and differs |
| p95 | The value that 95 percent of documents beat. Nearest rank: sort and take rank ceil(0.95 x n). Report n, the method and the window |
| Price as recorded | A price copied from the project knowledge file with its date; recorded for ten classes only; units written "$ per 1M" |
| Retry attempts | `LLM_MAX_RETRIES=3` means 3 total attempts, so at most 2 retries; only rate-limit, timeout, connection and 5xx errors are retried |
| Semaphore, token bucket | Per-process limits: in-flight calls (default 5) and call rate (default 60 per minute, starts full, sleeps instead of rejecting) |
| Served-model proof | Evidence of which model really answered: call events in the log or the model check verdict. A deployed config version is a permit; the log is the licence plate |
| UNAVAILABLE | Comparison status when an identity item is missing or empty; missing wins over different |
| Warm container | An eKYC runtime instance that keeps its first configuration load; a config change takes effect only after a fresh start |

## FAQ

### Choosing a model

**1. Which model is best?** None is best in general. The series judges a model for one role on four axes, on these forms, this data, at that time. A model that lost here may win on your documents. Real names appear only in Appendix D, and no page ranks models.

**2. Why do the pages say "Model class J" and not a name?** Names and availability change faster than the method. Classes keep the pages stable; Appendix D maps them to names "at the time of writing". Re-read the config before you quote a name.

**3. Is a cheaper model enough for the validator?** It can be, if its accuracy and stability hold. In the recorded study the cheapest classes were slow under load and unstable, and one filled defaults into blank boxes. A validator makes as many calls as the lane it checks, so its price per call matters as much as the extractor's (page 6).

**4. When should I change a model at all?** When the cause is reader quality (for example a weak validator causing false LOW), and cheaper levers (hint, postprocess, crop, second lane) did not fix it. A model change moves everything at once, so it is a late lever.

### Settings and routing

**5. Where do I change the validator model?** In the confidence feature config (`validator_model`) or the profile's embedded confidence feature block, in every copy that exists (git and deployed). Editing the profile `runtime` block moves the primary and not the validator.

**6. I wrote "effort low". Was it applied?** Only if the model's name routes to the reasoning path. A name that matches no prefix takes the default path: temperature sent, no effort, the provider's own default depth. Check the family by running the rule on the name, then read the call event or probe the reasoning tokens.

**7. Does a `gemini`-type model get an effort?** No. The service never sends effort on that path, and temperature is sent. Some models of that kind think by default and others do not, so "effort low" cannot be set for them through the service.

**8. Do I need a code change for a new model?** Not if its name already routes where you want. A new family prefix, a different token budget, a retry change or a limiter change is a code change with a unit test.

**9. What happens when a reasoning call runs out of tokens?** The service raises an error, does not retry it, and the segment returns empty fields with an error string. The budget is 8000, 20000 and 40000 tokens for low, medium and high. Count missing outputs in a small run when you raise or lower effort.

**10. What does `LLM_MAX_RETRIES=3` mean?** Three total attempts, so at most two retries. Only rate-limit, timeout, connection and 5xx errors are retried. The module docstring says "max retry attempts"; the loop shows the total.

### Evidence

**11. How many repeats do I need?** At least three per arm for a final comparison, with a per-cell majority. For a first look, one baseline and one candidate; run the other two of each only if the first pass improves and an audit says the gain is real.

**12. Why compare with the worst baseline run?** Because the baseline's own spread is noise. A candidate that beats only the best baseline run may be inside that noise. The gates in the repository are written against the worst baseline run.

**13. Is one baseline run enough?** The recorded validator verification used one baseline run and three candidate runs and says so as a limit. One baseline run gives no noise band; add repeats when the margin is small.

**14. How do I prove which model ran?** JP: read the call events (`llm_call_completed` carries model, role, family and, for reasoning calls, effort) in the arm's time window. eKYC: run the model check; the arm counts only on MODEL_CONFIRMED. The matrix refuses to start without an expected model and a verification method.

**15. Why did my eKYC candidate arm look identical to the baseline?** Probably because warm containers kept the old model: the config is fetched only when the cached copy is empty. Force fresh containers, then confirm the model in the logs before the arm counts (Case Q).

**16. An arm shows no errors but few fields. Is the model bad?** Not necessarily. A failed primary call returns empty fields with an error string, and the other lane can cover the document with an empty error list. Check the primary field count per document before you judge the model (Case CQ).

### Cost

**17. What does a document cost?** Not recorded. No file holds a cost per document, per form or per month, or a token count per document. Page 6 derives calls per document from the structure and multiplies by a recorded price; those figures are ILLUSTRATIVE.

**18. Is there a price for every model?** No. A price is recorded for ten classes in one knowledge file ("$ per 1M", as recorded). None is recorded for class A, which is the validator on three forms, or for the other cheap reader classes.

**19. How many calls does one document make?** It depends on the form: for one page with every region active, the derived counts range from 7 to 17 for the forms read at the time of writing, plus up to two extra attempts per failed call. The bbox call is part of the count and its saving when cancelled was not measured.

### Latency

**20. Is the harness latency the production latency?** No. The repository holds no production percentiles. Harness numbers come from a local runner over a shared proxy, with document concurrency 1 by default and a 120 s request timeout (the service read timeout is 300 s).

**21. Why does my p95 rise when load rises while each call takes the same time?** Queueing: the per-process limiter and the in-flight semaphore make calls wait. The call duration in the log includes the waits; the two waits are also logged separately, so read them to tell queueing from a slow model.

**22. When are two latency numbers comparable?** When the execution contract matches (parallelism, document concurrency, timeout, retries, and by hand the provider route, image detail, temperature and effort), the identity items of the pair match, and the runs were interleaved in one window. Otherwise say NOT_COMPARABLE or UNAVAILABLE.

**23. What is the difference between UNAVAILABLE and NOT_COMPARABLE?** UNAVAILABLE: an identity item is missing or empty on a side. NOT_COMPARABLE: it is present on both sides and different. The code checks missing first, so missing wins.

### Process and limits

**24. How do I roll a model change back?** As a config revert through the release procedure: the pre-push backup pinned once, the restore run by the user in their own terminal after a dry run, and the served model proved again. A code rollback is a redeploy of the previous image and a config compatibility check. The decision is the user's (Appendix E, rules 26 and 27).

**25. Who decides when a gate fails but the owner wants to ship?** The owner, in writing: the trade-off, its size, the name and the date go into the decision record and the change description. A consumer- or BU-facing choice is asked of the user and recorded.

**26. Are the screening and simulation scripts of the validator study in the repository?** No. They were scratch files outside the repository; only the method is documented. The committed analysis is the four-cell pairing, the matrix runner, the comparability check and the model check scripts.

**27. Does the demo call a real model, and can I use its numbers?** No model is called; models M1 to M6 are invented and every value is SIMULATION or ILLUSTRATIVE. The routing, retry, limiter and verdict rules mirror the real code. Do not use demo values as budgets or targets.

**28. When is all this overkill?** For a throwaway script, a prototype with no consumer, a model that policy fixes, or one role on one form that runs rarely. Keep the served-model check and a rollback line even then (page 10).

## Key points

1. A model is a role-fit decision on four axes; classes in the pages, names only in Appendix D.
2. The name decides the call path and an unknown name takes the default path silently.
3. Judge against the worst baseline run, with repeats, and prove the served model.
4. Cost and production latency are not recorded; every cost figure is ILLUSTRATIVE and every latency figure is harness only.
5. Missing is UNAVAILABLE, different is NOT_COMPARABLE, and an unmeasured axis is written "not recorded".

---

Back to [[Home]] | Related: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[Appendix G: Common Mistakes]]
