# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Workshop Exercise Answer Key]] | [[Home]] | Next: [[Appendix H: Package Index and Reading Paths]]

> AI reader note: use this page to warn a user before they repeat a known mistake and to diagnose a problem they describe. It consolidates the Appendix G tables of the other packages of the series into one list by category, with the lesson that answers each row. Every row has the mistake, why it hurts and what to do instead, plus a pointer: the package (named by the part of its Home title before the colon), the page or appendix, and the lesson id of this anthology (Appendix D). Rows were read in the Appendix G tables, takeaways or case pages of the cited packages on 2026-11-27; where a row was condensed, the source row wins. Counts that change with time are left out. Case letters are the series letters (told on page 8). Never add document values, ticket or job identifiers, URLs, host names or secrets when you use these rows in a ticket or a message.

---

## How to read the tables

| Column | Meaning |
|---|---|
| Mistake | What people do, in plain words |
| Why it hurts | The consequence the source page records |
| Do this instead | The control, in one line; the layer is named in the lesson |
| Pointer | Package and page or appendix, then the lesson of Appendix D. "A7" means the Appendix G of that package |

## 1. Ownership, layout and privacy

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Leaving an artifact without an owner, a home or a checker | It drifts; incidents came from the missing one of the three | Write the gap down ("none yet") and add the missing piece | Repository Architecture and Artifact Management p2; L01 |
| Putting scratch scripts, logs or value notes into a case's data folder | The folder holds the original and the one-row ground truth only; notes with values end up beside evidence | Use a scratch folder outside the repository | Repository Architecture and Artifact Management A7; L52 |
| Keeping the tracking store, caches or reports inside the repository or a synced folder | Customer-shaped data sits where git acts; a synced folder can overwrite files (Case BJ) | Use a runtime folder outside the repository and keep the workspace out of synced folders | Repository Architecture and Artifact Management A7; L53 |
| Writing ticket progress into the repository README | A living document once collected ticket notes and identifiers and forced a clean restart of history | Keep the README to repository-level facts; ticket progress lives in the local case | Repository Architecture and Artifact Management A7; L01 |
| Tracking a "development only" key in a test config | A real key stayed in history and needed a rotation (Case BG) | Read keys from environment variables, track an example file, flag keys in review | Repository Architecture and Artifact Management A7; L40 |
| Putting document values in a handoff, knowledge file, PR, tracker comment or doc | Customer data reaches a wider audience | Use counts, hashes, field names and identifiers; values stay in ignored sources | Repository Architecture and Artifact Management A7; L02 |
| Leaving a credential in a private note | Notes sit outside the repository checks (Case BQ) | Triage notes into reviewed docs and purge the source (manual) | AI Agent Harness Governance p7 (lesson 23); L18 |
| Trusting a note over the code | Notes age faster than code; one note named a "current" model that no longer ran (Case AT) | Re-read the current config or code before relying on a note | Model, Cost and Latency Playbook p3; L18 |

## 2. Git and workflow

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Committing on the shared branch of a service repository (Case BC) | The commit has to be moved, and a push would publish it | A worktree per ticket and a branch from a freshly fetched base; the hook asks | AI Agent Harness Governance A7; L43 |
| Using stash or clean where private ignored folders exist | Ignored files have no history; a lost stash has no second copy | Use a separate worktree to switch work; never reset, restore or clean work you did not create | Repository Architecture and Artifact Management A7; L43 |
| Typing a multi-line commit message into the terminal (Case BE) | The text came out duplicated and was once written into the commit object | Write the message to a file, check it, commit from the file | Repository Architecture and Artifact Management A7; L43 |
| Bypassing the pre-commit hook without approval | It is the only automatic guard on docs, map and cases | Fix what the hook reports; if a bypass is needed, ask the user | Repository Architecture and Artifact Management A7; L08 |
| Forgetting a tag before a destructive step | There is no named state to return to | Tag first | Repository Architecture and Artifact Management A7; L43 |
| Retrying a rebase that fails falsely on a clean tree (Case AR) | Tracked files with a literal asterisk in the name trip it every time | Use a merge when the diffs do not overlap | Config and Release Governance A7; L43 |
| Syncing a mirror from a branch that is not merged (Case BO) | The mirror holds unmerged config and the failures show up later in unrelated tests | Sync only after the merge, from the integration branch; rerun all suites | Repository Architecture and Artifact Management A7; L41 |

## 3. Numbers, denominators and noise

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Quoting a rate without its denominator and count | Different denominators are quoted as "the error rate"; three rows can show 100 percent | Name the denominator and put the set size beside every number | Confidence and Review Economics A7; Trustworthy Evaluation A7; L31 |
| Quoting a form-wide LOW rate | A field that is LOW on every document disappears in the average | Report LOW per form-field pair | Confidence and Review Economics A7; L31 |
| Treating missing ground truth as zero | The metric punishes the model for a data gap | Missing is "unavailable"; leave it out of denominators | Trustworthy Evaluation A7; Form and Country Onboarding A7; L31 |
| Calling a field wrong from an exact mismatch alone | Exact counts formatting differences as errors | Canonical decides; exact only diagnoses | Confidence and Review Economics A7; L44 |
| Reading a LOW row as an error | A LOW row is not an error until a reviewer or ground truth says so | Split LOW rows by who was right before choosing a lever | Confidence and Review Economics A7; L49, L03 |
| One run per side | Model runs are not deterministic; without an A/A control you cannot call a change signal or noise | Three repeats, an A/A control, compare with the worst baseline run | Confidence and Review Economics A7; Model, Cost and Latency Playbook A7; L24 |
| Running baseline and candidate hours apart | Provider speed and answers vary by time of day | Compare arms back to back in one session | Model, Cost and Latency Playbook A7; BU Bugfix Workflow A7; L25 |
| Judging on the average | An aggregate gain hid one printed-layout document that got worse (Case AG) | List every document that got worse before any PASS | Extraction Pipeline Patterns A7; BU Bugfix Workflow A7; L23 |
| Reading a zero difference as a result | The parameter may not have been in effect (Case DC) | Prove the change in the run log or with a probe first | Confidence and Review Economics A7; Form and Country Onboarding A7; L48 |
| Comparing latency across different execution contracts | The numbers are not comparable | Record the contract or say "not comparable"; concurrency above one is load evidence | Model, Cost and Latency Playbook A7; Form and Country Onboarding A7; L39 |
| Reporting a pass on one document, one run or a smoke as approval | A smoke, one document or a local run is not DEV, UAT or production approval | Say what was verified and where; "local, not production approval" | Confidence and Review Economics A7; Trustworthy Evaluation A7; L13 |

## 4. Ground truth and datasets

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Editing a frozen ground truth, or the ground-truth file by hand | History is lost and past scores become unverifiable | A correction is a new child version with a trigger, a decision and a confirmation | Form and Country Onboarding A7; Trustworthy Evaluation A7; L29 |
| Filling an expected value from the system's own output | You score the system against itself | Use the BU value or an explicit owner rule and say the value is derived | Trustworthy Evaluation A7; BU Bugfix Workflow A7; L29 |
| Using a self-authored ground truth without a visual re-check (Case DN) | The first mismatches may all be errors of the authored file | Record who confirmed it and reopen the image for every mismatch | Form and Country Onboarding A7; L29, L56 |
| Choosing the "newest" dataset by name, date, order or memory (Cases AP, BI, DP) | You may score correct output as wrong, or keep a stale pin for weeks | Read the version chain; pin it with its hash; search for the old name | Trustworthy Evaluation A7; Config and Release Governance A7; L33 |
| Swapping the pin format | The newer-version check goes blind (Case BI) | Pin in the documented order and run the case validation after pinning | Repository Architecture and Artifact Management A7; L33 |
| Promoting a BU case so that confirmed fields are skipped by policy (Case C) | The pack scores zero fields and can never fail | Scored cells must equal confirmed cells; read the count in every pass | Trustworthy Evaluation A7; L30 |
| Writing the schema before opening the ground-truth file | Fields the file lacks, or the reverse, and silent skips | Open the file first; derive the schema from the key row | Form and Country Onboarding A7; L54 |

## 5. Levers, prompts and post-processing

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Choosing a lever before asking which layer owns the symptom | Wording cannot reach a merge (Case AE) | Fill the symptom-to-layer worksheet first | Extraction Pipeline Patterns A7; L20 |
| Editing a whole-page prompt to fix one sparse field | The model regenerates every field; unrelated cells move (Case J) | Give the field its own reader: a second-lane crop | Extraction Pipeline Patterns A7; L19 |
| Prompting for a constant or an exclusivity the output can compute | The prompt is ignored (Case AI) | Set it by rule | Extraction Pipeline Patterns A7; Form and Country Onboarding A7; L45 |
| Copying a pin from ground truth with a typo | The rule writes the wrong value on every document (Case A) | Confirm the value with the owner; prefer removing the pin | Extraction Pipeline Patterns A7; L22 |
| Using a hint for a perception problem | If the model cannot see a stroke, no sentence makes it see | Crop, DPI, second lane or model | Extraction Pipeline Patterns A7; L46 |
| Widening a margin instead of moving the one edge that misses | A taller crop reaches the other layout but brings distractors (Case AD) | Change one edge, margin or DPI at a time, then check every layout | Extraction Pipeline Patterns A7; L20 |
| Changing more than one thing in a variant | You cannot tell which change worked | One change per variant and per round | Extraction Pipeline Patterns A7; BU Bugfix Workflow A7; L47 |
| Switching on a second lane without its own rules and hint review | Unformatted second-lane values replace clean first-lane values | Give the second profile its own rules, and run the validator on the same bundle | Extraction Pipeline Patterns A7; L20 |
| Tuning a hint to the test set | Document-specific wording passes the sample and fails in production (Case AA) | Audit the candidate for document-specific wording before extra repeats | Confidence and Review Economics A7; L19 |

## 6. Models, cost and routing

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Writing "effort low" for a name the service does not route as reasoning | The default path ran; results labelled "low" were really "default" (Case AY) | Run the routing rule on the name and prove effort from the call events | Model, Cost and Latency Playbook A7; L58 |
| Forgetting the other roles after a routing change (Case CI) | A prefix update can switch off an unrelated role | Re-check every role that uses the rule | Model, Cost and Latency Playbook A7; L58 |
| Assuming a parameter was sent | The effort was never sent for a new family (Case W) | Check the routing and the run log | Confidence and Review Economics A7; L48 |
| Editing the runtime model to change the validator | The validator does not read that block; only the primary moves | Edit the confidence feature config | Model, Cost and Latency Playbook A7; L09 |
| Picking a model by headline score or price per token | Forms and scans differ; the validator makes as many calls as its lane | Screen on frozen documents with the canonical comparator; measure retries and time | Model, Cost and Latency Playbook A7; L09 |
| Letting a model fill a blank box (Case CO), or a swap shift separators (Case T) | A default becomes a false LOW; separators change | Read blank-field behaviour and separators on their own | Model, Cost and Latency Playbook A7; L59 |
| Treating a failed arm as a bad model (Case CQ) | A silent primary failure covered by the second lane looks like a model failure | Record the primary field count per document and require a minimum | Model, Cost and Latency Playbook A7; L27 |
| Fixing the symptom of an empty validator and calling it done (Case Y) | The first fix was reverted; the cause was elsewhere | Find why the paths differ; gate missing output at zero | Confidence and Review Economics A7; L26 |
| Putting a cost per document in a slide without a source | The repository records none | Count calls per document; label any price ILLUSTRATIVE | Model, Cost and Latency Playbook p6; L60 |

## 7. Config, releases and environments

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Treating "merged" as "deployed" | The running service reads the database copy and the deployed build | Say merged, deployed and verified separately; verify with a real job | Config and Release Governance A7; L35 |
| Pushing config before the code that reads it | An unknown key or rule type is ignored or fails | Code first, then config; check API and worker are on one build | Config and Release Governance A7; L35, L37 |
| Pushing the profile without the feature-config item (Case AJ) | The first real job fails | Push both stores and test one real job per form | Config and Release Governance A7; L35 |
| Believing "Uploaded" in the output | The scripts print success whatever the target or content | Read back with a second backup and a diff, then run a real job | Config and Release Governance A7; L36 |
| Pushing from a feature branch or a ticket worktree (Case AK) | It overwrites another ticket's item | Push from a clean checkout of the merged branch | Config and Release Governance A7; BU Bugfix Workflow A7; L05 |
| Exporting a cloud login for a whole session, then running tests (Case AN) | Tests reached the real service | Set the login inline for one command; unset before tests | Config and Release Governance A7; Confidence and Review Economics A7; L34 |
| Assuming a setting is picked up instantly (Case Q) | A setting read once per warm container keeps the old value | Say "most likely from the next job" and verify the effective value | Config and Release Governance A7; L37 |
| Assuming the production login is read-only at the cloud level | It was not verified; the rule is procedural | Ask DevOps and record the answer | Config and Release Governance A7; L50 |
| Promising an automatic rollback | Rollback is manual and was not rehearsed | Name triggers and the decider; rehearse once in UAT | Config and Release Governance p7; L06 |

## 8. Evidence and triage

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Analysing the reporter's screenshot instead of the stored original (Case AW) | You test a different document | Fetch the original, record name, size and hash | Observability and Incident Triage A7; BU Bugfix Workflow A7; L15 |
| Not knowing which environment the job ran in | You trace the wrong system and find nothing | Ask; a job missing in one environment is often in another | Observability and Incident Triage A7; BU Bugfix Workflow A7; L15 |
| Saving the trace days later (Case AX) | Records may have expired; no period is documented | Save the trace the day the report arrives; rerun and record a new job if it is gone | Observability and Incident Triage A7; L15 |
| Theorising before collecting the four artifacts | "The model" is the tempting wrong first theory (Cases Q, AU, AO) | Collect trace, original with hash, config snapshot and stored result first | Observability and Incident Triage p2; L38 |
| Writing "flaky" or "model drift" without proof | An unproven cause hides an open question (Case AO) | "Not identified", with the list of what was checked | Config and Release Governance p8; L16 |
| Overwriting evidence by rerunning a tool (Case BN) | The second job replaced the first | Label each output and copy before rerunning | AI Agent Harness Governance p7 (lesson 31); L52 |
| Not comparing what the harness feeds the model (Case AU) | Scores that production does not reproduce | Compare image size and file handling with production | Form and Country Onboarding A7; L32 |

## 9. Contracts and communication

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Starting from "not recognised" and tuning the prompt (Case F) | The stored value may be right and only the shape wrong | Compare the stored value with the original first, then choose the track | Contract Changes and Stakeholder Communication A7; L10 |
| Coding before writing options (Case EN) | The expensive design looks complete in a unit test | Write two or three options with blast radius first; keep the rejected one | Contract Changes and Stakeholder Communication A7; L11 |
| Recording a default as the user's decision | The record claims an answer nobody gave | Write `default`, say why, list the open item | Contract Changes and Stakeholder Communication A7; AI Agent Harness Governance A7; L12 |
| Proving the shape with a local pipeline run, or from the stored record (Cases EO, BM) | The shaping lives in the router and the record may differ | Read the result endpoint | Contract Changes and Stakeholder Communication A7; L14 |
| Switching the key on before the decisions exist | The change is live with unanswered questions | Record the four decisions first | Contract Changes and Stakeholder Communication A7; L12 |
| Writing "approved" or "validated" after a local run | A local run is not approval | "Local, not production approval" | Contract Changes and Stakeholder Communication A7; L13 |
| Writing "no regression" without counts (Case ES) | It cannot be checked | Numbers, the set, and a "not proven" line | Contract Changes and Stakeholder Communication A7; L13 |
| Deleting a wrong comment | History is lost | Post a correction as a new comment | Contract Changes and Stakeholder Communication A7; L13 |

## 10. Agents and controls

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Writing a rule in the agent file and assuming a hook enforces it | The hook may not match the text, or may be absent | Check the control catalogue; label unenforced rules as advice | AI Agent Harness Governance A7; L07 |
| Calling a hook a security boundary | It reads command text and fails open | Say "guard rail"; keep every rule in the agent text; a human runs production writes | AI Agent Harness Governance A7; L08 |
| Marking the approval step done because the work is done | The flag is advisory | Mark it after a person says yes and copy the answer into the record | AI Agent Harness Governance A7; L08 |
| Treating the case file as an audit log | There is no actor and no event log | Call it an attestation log | AI Agent Harness Governance A7; L08 |
| Trusting that a passing lint means the text is true (Case BF) | The linter checks dates, paths and size, not truth | Compare step text with code by hand when either changes | AI Agent Harness Governance A7; L18 |
| Recording runs before writing the plan | Model calls are spent with no variants, gates or approver | Write the plan first; the validator refuses runs without one | AI Agent Harness Governance A7; BU Bugfix Workflow A7; L21 |

## 11. Using this anthology

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Quoting a lesson as a universal law | Each is "what we found on these forms, at that time" | Say so, and open the cited page | Page 10; L09 |
| Quoting the short stop-rule form of a source package | Other packages quote a shorter form than the code | Use the full rule once, with the code as the basis, and name the loop | Page 8 (D1, D2); L17, L57 |
| Reading a checklist run as approval | A checklist, a smoke or one document is not DEV, UAT or production approval | Keep the release procedure | Appendix E; page 10 |
| Copying a ticket-like identifier from an older page or the lessons file | It breaks the privacy rule of the series | Use case letters and section names | Page 8 (D4, D10) |
| Adopting forty lessons at once | Nobody owns forty controls | Five habits first; one lesson at a time with an owner | Page 10; L01 |
| Quoting a count without "at the time of writing" | Counts change; the code wins | Add the wording, or leave the count out | Page 8 (D14) |

## Key takeaways

1. The same classes of mistake recur across packages: missing owner, unchecked copy, a number without identity, a pass on one document, a lever in the wrong layer, a setting not in effect and a message that says more than the evidence.
2. Each row names the lesson that answers it; the cheapest control is often a template or a habit, and a script comes after a rule is broken twice.
3. Most rows are about what ran or what was compared, not about how clever the change was.
4. Condensed rows point to the Appendix G of the source package; the source row wins.
5. Add a row here only with a source page; do not invent mistakes, numbers or commands.

---

Related: [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix D: Lesson Catalogue]] | [[Appendix E: Decision Checklists]] | [[Appendix H: Package Index and Reading Paths]]

Navigation: Previous: [[Appendix F: Workshop Exercise Answer Key]] | [[Home]] | Next: [[Appendix H: Package Index and Reading Paths]]
