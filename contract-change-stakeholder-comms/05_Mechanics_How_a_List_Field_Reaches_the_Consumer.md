# 5. Mechanics: How a List Field Reaches the Consumer

Navigation: Previous: [[4. Design Options and Blast Radius]] | [[Home]] | Next: [[6. Decisions to Record and Who Makes Them]]

---

**Time:** 5 minutes.
**Say this:** "Follow one field from the config file to the consumer. A key in the extraction feature config names the field. The executor copies the names into a marker. The marker is stored with the job. When the consumer calls the result endpoint, the router reads the marker from the stored job and turns those fields into lists. Two consequences matter for the people who talk to BU: the shape depends on the job, not on today's config; and removing the key does not change jobs that already exist."

All statements on this page were read in the service code at the time of writing. Service paths are relative to the service repository.

## The path in six steps

| # | Step | Where (service repository) | What happens |
|---|---|---|---|
| 1 | Config key | The extraction feature config of the form (`<country>#<form>/*#general_genai_extraction.json`) | `response_list_fields` is a JSON array of field names; a comment key next to it says to remove the key to revert to text |
| 2 | Executor | `app/pipeline/executor.py` | When it resolves a feature it reads `response_list_fields` and appends each name, without duplicates, to the context metadata under `responseListFields` |
| 3 | Result object | `app/pipeline/context.py` | `to_dict` adds a `responseListFields` key only when the list is not empty |
| 4 | Worker | `app/worker/tasks.py` | Stores the `to_dict` result with the job when it is done |
| 5 | Router | `app/routers/ocr.py` (`check_result`) | For a completed job, builds the set of list fields from the stored result and shapes those fields |
| 6 | Helper | `app/pipeline/response_shape.py` (`to_response_list`) | Turns text or a list into a de-duplicated list of trimmed, non-empty strings |

```mermaid
sequenceDiagram
  participant Cfg as Feature config
  participant Ex as Executor
  participant Pl as Pipeline and confidence
  participant St as Job store
  participant Rt as Result endpoint
  participant Co as Consumer
  Cfg->>Ex: response_list_fields names
  Ex->>Pl: run, values kept as text
  Ex->>St: result plus responseListFields marker
  Co->>Rt: GET result for a job
  Rt->>St: read stored result and marker
  Rt->>Rt: shape marked fields with to_response_list
  Rt-->>Co: list for marked fields, text for the rest
```

## What the router does, exactly

For each document field that is not one of the two top-level fields (`imageQuality`, `isBlankPhoto`, which are never shaped):
- If confidence results exist for the field, `value` and `validator_value` are each passed through the helper when the field is in the marker set. The confidence label, the match type and the fuzzy score are copied unchanged.
- If no confidence results exist, the raw value is shaped.

The response schema types `value` and `validator_value` as any value (or none) and the confidence label as HIGH, LOW or none. That is why one field can be text in one job and a list in another without a schema error. A consumer with strict types must handle both during a transition. There is no machine-readable type for these fields in the schema, so the field-name page (page 7) is the only place where consumers learn the type.

## The confidence step stays on text

In the confidence code, the primary and the validator values are converted with `str(value)` (empty string for none) before they are compared. If a list travelled through the pipeline, `str` of a list is the text of the list as the language prints it, not the text a validator returns. That would shift the comparison. This is a consequence read from the code, not a measured rate. The helper's own docstring states the design: the pipeline keeps these fields as text, so the conversion happens only when the result is built.

## The splitter

The helper splits text on these separators: carriage return, line feed, comma, semicolon, the full-width and ideographic commas, middle dots, the full-width semicolon, the ideographic and full-width full stops, and an ASCII full stop only when neither neighbouring character is a digit (so a decimal number stays whole). It then trims, drops empty items and removes duplicates while keeping the order. `None`, blank text and an empty list all give `[]`.

| Input (SIMULATION) | Output |
|---|---|
| `"Rider X\nRider Y"` | `["Rider X", "Rider Y"]` |
| `"A, B; A"` | `["A", "B"]` (duplicate removed) |
| `"2.5"` | `["2.5"]` (decimal kept) |
| `""`, none or `[]` | `[]` |
| `"Item A, type 2"` | `["Item A", "type 2"]` (an item that contains a separator is split; Case EP) |

The last row is a class of failure, not a bug report: a splitter cannot know whether a separator belongs to an item. The accuracy of the split on real data was checked on a small ground-truth sample only, at the time of writing.

## Stored jobs and rollback

Because the router reads the marker stored with the job (step 5), the shape of the answer for a stored job follows the marker, not the config at request time. This is an inference from reading the three code paths, stated in series words.

| Job | Marker | What the consumer gets |
|---|---|---|
| Completed before the key existed | none | Text |
| Completed while the key was on | present | A list, even if the key is removed later |
| Completed after the key was removed | none | Text |

So removing the key reverts new jobs only. The config comment "remove this key to revert to text" reads as a full revert; for stored jobs it is misleading. To change stored jobs you would need code or reprocessing, and neither is designed. This is why `stored_jobs` is a named decision on page 6, and why the notice to consumers on page 7 says what stored jobs return (Case EQ: stored jobs keep their stored shape).

## Other readers of the same field

| Reader | What it does |
|---|---|
| The audit comment | Must be built from the API result, because the stored record holds the pipeline format (text); Case BM built one from the stored record and had to post a correction |
| The local pipeline lane | Returns text, because shaping lives in the router; it cannot show a contract change (Case EV) |
| The evaluation scorer | Copies the separator expression and joins both sides after splitting, so a list is not scored wrong because of its shape (Case AQ) |

The separator expression exists twice, in the service and in the scorer. A comment says they must match. No test asserting equality was found in the files read, at the time of writing; treat a change to one as a change to both.

## Tools that prove the shape

| Tool | Use | Limit |
|---|---|---|
| Shape probe (`api_result_shape_probe.py`) | Calls the real result endpoint of a checkout with fake job records built from stored pipeline outputs | Output holds document values: keep it local |
| Compare tool (`list_contract_compare.py`) | Counts markers, value kinds, list sizes, confidence labels, exact match | Hard-coded to one form's folder; default field is one field; its split check uses line breaks only |

Both are covered in [[Appendix C: Command Reference]].

## Key takeaways

1. A config key names the fields; the executor stores the names as a marker with the job; the router shapes the marked fields when the result is built.
2. The confidence step compares text, so the pipeline never holds lists; this is why the change sits at the boundary.
3. The shape of a stored job follows its marker: removing the key reverts new jobs only.
4. The splitter is a heuristic; an item that contains a separator is split, and the type is not pinned in the schema.
5. Check the other readers: the audit comment, the local lane and the scorer.

---

Related: [[4. Design Options and Blast Radius]] | [[6. Decisions to Record and Who Makes Them]] | [[7. The Message Set: Jira, PM, BU, Manager]] | [[Appendix H: Source Map and Where to Look in the Repository]]

Navigation: Previous: [[4. Design Options and Blast Radius]] | [[Home]] | Next: [[6. Decisions to Record and Who Makes Them]]
