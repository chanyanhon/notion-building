# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]

> AI reader note: use this page to warn a user before they repeat a known mistake in choosing or changing a model, and to diagnose a problem they describe ("my arm shows no difference", "the effort did nothing", "the p95 doubled", "the validator did not change"). Every row has the mistake, why it hurts and what to do instead. The rows come from the cases of this series (pages 1 to 8, told by letter without ticket ids, job ids or values), from reading the service code (routing, effort, retry, limiter, configuration chains), the evaluation and workbench code (matrix runner, comparability, pairing), the repository guides, the BU Bugfix and release agent files, and from the demo's silent-failure scenarios (page 9). A row that rests on a statement we did not verify says so. Marks: Case letters refer to [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]]; "demo" means the synthetic demo, where every value is SIMULATION; "recorded" means a figure copied from a project note. Models are written as class labels; real names are only in [[Appendix D: Model Role and Setting Catalogue]]. Never add document values, job ids, ticket ids, account ids, table, bucket or log-group names, host names or URLs when you use these rows in a ticket or a message.

---

## Choosing a model

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Choosing a model from a public headline score | Our forms, handwriting and scans differ; no frozen reference | Screen on frozen documents scored with the canonical comparator (page 5) |
| Judging one model for every role | A role has habits that overall accuracy hides: filling blanks, format drift, drawing boxes | Judge per role and test the role's habits (page 2) |
| Reaching for a model change as the first lever | A model moves everything at once; a cheaper lever may fix it | Follow the lever order: hint, postprocess, crop, second lane, then model |
| Reading accuracy alone | The accurate candidates can also be slow, retry a lot or flip many cells (Case CN) | Put accuracy, stability, latency and cost in one scorecard (Appendix A) |
| Picking the validator by price per token | The validator makes as many calls as the lane it checks, and a cheap one can be unstable or slow | Measure accuracy, flips, retries and time; estimate calls per document (page 6) |
| Ignoring blank-field behaviour | A model that writes a default into a blank box creates false LOW (Case CO) | Score blank fields on their own line before the headline number |
| Assuming a premium class is better | The premium class in the recorded study had many retries and was slow; an eKYC arm of a newer class at default effort failed the gates (Cases CN, CP) | Measure on your forms; accept no price signal as a quality signal |
| Assuming a stronger validator removes review | Two readers can agree on a wrong value; escaped HIGH-wrong remains | Gate on escaped HIGH-wrong and keep human review (page 10) |
| Concluding from a gap of a point or two on a small set | One document can move several points; repeats of one setup differ cell by cell | Repeat, take a per-cell majority, compare with the noise band |
| Quoting a recorded result as a model ranking | Every result is on these forms, this data, at that time | Say "on these forms, at that time"; re-measure for yours |

## Settings and configuration

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Editing `runtime.model` to change the validator | The validator does not read the profile `runtime` block; only the primary moves | Edit the confidence feature config or the profile's confidence feature block (Appendix D) |
| Changing the git copy and calling it deployed | The deployed copy in the configuration tables is what runs | Change both copies; read back the deployed items |
| Pushing the profile without the feature-config items | The validator model may live in the feature-config item (recorded) | Push both tables; test one real job per form |
| Changing the primary but not the second lane | Lane B reads only its own bundle's `runtime` block | Change the Lane B profile as well, or say that it keeps the old model |
| Copying a profile wholesale | A production-only key (for example `reasoning_effort`) can be dropped (recorded) | Diff the item keys before you push |
| Expecting the remote overlay to override a profile | It is only the last fallback after the profile and feature configs | Set the value where the chain reads it first (Appendix D) |
| Writing a malformed model id | Client creation failed inside a handler and the classifier answered with the fallback class in about 0.3 s and an empty name (Case CT) | Validate model ids in a config test; treat "fast and empty" as a symptom |
| Trusting a note that names the "current" model | The knowledge file still presented older roles after the swap (Case T) | Re-read the profiles and feature configs; date every "current" |
| Believing classification rejects reasoning models because a docstring says so | The service only logs a notice and passes the effort; the default profile uses a reasoning-family model | Read `service.py`, not the config docstring |
| Setting a bbox model whose name routes to the reasoning family | The detection is not started: no boxes, no review image, no error (Case CI) | Keep the bbox model on the `gemini` path or accept no review images on purpose |
| Forgetting the other roles after a routing change | A prefix update can switch off an unrelated role (Case CI) | Re-check every role that uses the routing rule |
| Not re-syncing the config mirror and the test expectations after a model change | The evaluation mirror must equal the service profiles; counts and validator expectations in tests drift | Sync after the merge, update the sidecar hash and expectations, rerun all suites |

## Calling a model: effort, budget, retries

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Writing "effort low" for a name the service does not route as reasoning | The default path runs: no effort sent, temperature sent, the provider's default depth; results labelled "low" were really "default" (Case AY) | Run the routing rule on the name; read the call event; probe reasoning tokens |
| Expecting an effort on the `gemini` path | The service never sends it there; some models think by default and others do not | Treat effort as not settable; measure the model as it is |
| Expecting the profile temperature to reach a reasoning model | The reasoning path omits temperature | Do not tune temperature for those models |
| Ignoring that hidden reasoning shares the completion budget | A truncated answer raises an error, is not retried and leaves an empty segment (Case Y) | Check for `length` finishes in a small run; count missing outputs |
| Raising effort to fix a wording or format problem | Medium was no better than low and about 24 percent slower on one fix (Case CW) | Fix the wording or the rule; judge it on repeats |
| Reading `LLM_MAX_RETRIES=3` as three retries | It is three total attempts: at most two retries | Count 3 attempts per failed call in latency and cost bounds |
| Expecting every error to be retried | Only rate-limit, timeout, connection and 5xx errors are; 400, 401, 422 and truncation fail at once | Read the retry list before you explain a failure |
| Assuming the schema is enforced on the `gemini` path | It is a text hint unless the call asks for strict output; a mistake shows as a parse error or a wrong field | Check the output shape; use the strict option only where the code does |
| Assuming an image allowlist or image stripping protects you | The service has none; production sends images to a reasoning primary; `supports_vision()` is never called | Test image input with a direct call through the production path |

## Evidence and noise

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Comparing one run with one run | No noise band; a single run ranks noise (Case CN) | At least 3 repeats and a per-cell majority for a final comparison |
| Comparing against the best baseline run | The baseline's own spread is noise | Gates are judged against the worst baseline run |
| Starting 3 + 3 automatically | Expensive runs on a candidate that fails the first pass | Run 1 + 1 first; run the rest only after an audited improvement |
| Running baseline and candidate hours apart | Provider speed and answers vary by time of day | Interleave them in one window |
| Editing a profile while a run reads it | The run is contaminated | Stop, restart the run, then edit |
| Judging a wording on one run | Wordings gave very different results at temperature 0 (recorded) | Probe with repeats, for example 15 documents times 6 |
| Reading the aggregate and skipping the per-document list | A gain can hide a regression on a printed layout (Case AG) | List every document whose target field got worse before PASS |
| Passing on the reported document only | Other release documents got worse (Case B) | Full set plus the bug-case pass |
| Skipping the BU-case pass | A promoted case can regress | Keep `--bu-cases auto` and read that pass separately |
| Using a harness input that differs from production | An older runner rendered images about 1.33 times larger than production (Case AU) | Send the original bytes at the production page size |
| Trusting an arm because it shows no errors | A failed primary can be covered by the other lane with an empty error list (Case CQ) | Assert a minimum primary field count and block the arm |
| Scoring a blocked condition as zero | A zero is a measurement; a block is "not scored" | Report BLOCKED with the reason |
| Adopting a change because LOW went down | A third read halved the modelled LOW and raised escaped HIGH-wrong (Case CV) | Gate on escaped HIGH-wrong |
| Citing the validator-study scripts as repository tools | They were scratch files outside the repository | Cite the committed pairing analysis, the matrix runner and the check scripts; describe the method |

## Proving which model ran

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Treating a deployed config version as proof | Warm containers kept the old model; the arm differed only by noise (Case Q) | Read the model events in the arm's window; require MODEL_CONFIRMED |
| Not forcing fresh containers for an eKYC arm | The configuration is fetched only when the cached copy is empty | Force a cold start, then run the model check |
| Not recording the effort proof | An arm may run at a hidden default (Cases AY, CP) | Record the call event or the reasoning-token probe |
| Looking for the model in the JP API response | No model identity field was found in the result metadata of the code read; this is a statement about the code, not a live log | Read the call events (model, role, effort) |
| Believing the model proof of one arm holds for the next | A later arm can hit another container or another proxy route | Prove each arm |

## Cost

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Quoting a cost per document as a measurement | None is recorded; every figure is ILLUSTRATIVE or SIMULATION | Label the figure, state the formula and the assumptions |
| Treating the recorded price table as current | It is a snapshot with no date column and no price for several classes | Re-read the provider's list; record the price and its date with the run |
| Treating "no price recorded" as zero | The cheaper validator class has no recorded price at all | Write "not recorded" |
| Forgetting the speculative bbox call and the Lane B validator calls | The call count is understated | Use the formula of page 6 and count events |
| Forgetting retries in cost and time | Up to 2 extra attempts per failed call | Add the retry term; track the retry rate |
| Waiting for the workbench to show a cost metric | The publication check looks for one and warns; nothing in the repository produces it | Record tokens, price and calls per document yourself |

## Latency and the execution contract

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Quoting harness latency as production latency | The repository has no production percentiles; the harness runs over a shared proxy | Write "harness only" |
| Comparing p95 across different concurrency, timeout or retries | Queueing and the 120 s versus 300 s timeout change the number | Fill the execution-contract record first (Appendix A) |
| Reporting a p95 without n, method or window | With 20 documents p95 is the second-slowest; methods differ | Report n, nearest rank or other, and the window |
| Assuming the service defaults are the deployed values | The limiter and concurrency defaults were not confirmed in the deployment files | Say "default" unless you read the running service |
| Raising harness concurrency above the owner's cap | One focused-crop profile hung at 6 (recorded, Case CS) | Keep to 3 for validator-only and matrix runs; label any load arm separately |
| Saying "not comparable" for a missing contract value | The code says UNAVAILABLE for missing and NOT_COMPARABLE for different | Use the code's words; missing wins |
| Assuming the runner's four contract keys cover the eight documented items | Provider route, image detail, temperature and effort are not among the four | Record the other four by hand |
| Ignoring the limiter ceiling | At the default 60 calls per minute, a 17-call document gives about 3.5 documents per minute per process (derived) | Read the deployed limiter before capacity claims |

## Deploy, rollback and decisions

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Writing the rollback after the deploy | Nobody knows the old value or where it lives | Fill the rollback note before approval (Appendix A) |
| Taking a second backup after a half-push | It captures the half-pushed state | Pin the pre-push backup once |
| Running the push or the restore yourself | The release rules reserve them for the user in their own terminal | Ask the user; they run them; a restore needs a dry run |
| Deploying in the wrong order | Code, profile and feature configs can disagree | Code first, then profile, then feature configs |
| Shipping with a failed gate, quietly | An accepted regression is a decision with a name | Write the trade-off, its size, who accepted it and the date (Case CY) |
| Deciding a consumer-facing choice yourself | The choice is the user's | Ask, record the answer; if the user is unavailable, take the safer default and list it as open |
| Calling a smoke or a local arm approval | It is not DEV, UAT or production approval | Follow the release procedure |

## Reporting and privacy

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Writing "model drift", "flaky", "proven" or "no regression" without proof | Banned wording without evidence | Write counts, run ids and dates |
| Putting real model names into pages, tickets or messages that outlive the next config change | The name ages; the note becomes stale | Use classes; keep names in Appendix D with a date |
| Pasting document values, job ids or log lines into a record | Customer data leaves the machine | Field names, counts, hashes and labels only |
| Putting scratch scripts or value notes into the case's data folder | The folder holds the original and the one-row ground truth only | Use a scratch folder outside the repository |

## Key points

1. Most mistakes here are silent: the setting was not applied, the model did not run, the failure was swallowed or the numbers were measured in different conditions.
2. Check the key chain, the family path and the effort proof before the first run.
3. Compare with repeats, against the worst baseline run, in one window, with a per-document list.
4. Cost is not recorded and latency is harness only; label every figure accordingly.
5. Write the rollback before the deploy, and record every accepted trade-off with a name.

---

Back to [[Home]] | Related: [[1. Why Model Choice Becomes Guesswork]] | [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]] | [[Appendix E: Model Decision and Gate Rules]]
