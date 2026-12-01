"""Turn the evidence in the logs into HYPOTHESES: candidates for the case tool's root-cause values and tracks, with the
evidence that supports each, what is still needed before a bucket may be written, and what to check next.

SIMULATION. The rules never assert a cause: a hypothesis exists only if it has evidence lines, and 'not enough evidence' is
a valid result. A bucket is a claim; this tool names candidates (values of ``cases.py`` ROOT_CAUSES, tracks of
``case_workflow.py`` TRACKS) and lists the proof the series asks for (page 6). The thresholds marked [demo] are choices of
this demo, not repository rules.

Exit codes: 0 at least one SUPPORTED hypothesis, or a trace with no red flags; 3 INCONCLUSIVE (no trace, or only PARTIAL
evidence); 2 bad usage.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

import schema as S  # noqa: E402
from common import EXIT_INCONCLUSIVE, EXIT_OK, EXIT_USAGE, SIM_NOTICE, fmt_s  # noqa: E402
from logio import Rec, filter_job, known_job_ids, load_records, unbound_count  # noqa: E402
from sources import add_source_args, load_source  # noqa: E402
from trace import find_record, stored_counts, summarise  # noqa: E402

SUPPORTED, PARTIAL = "SUPPORTED", "PARTIAL"
WAIT_SHARE_MIN = 0.25        # [demo] waiting share of summed call time that counts as saturation
SEM_MAX_MIN_S = 1.0          # [demo] largest single semaphore wait that counts
STORM_MIN_JOBS = 3           # [demo] jobs with retries before it is called a pattern
STORM_MIN_SHARE = 0.30       # [demo] share of the jobs in the file
SKEW_MIN_JOBS_PER_SHAPE = 2  # [demo]
RATIO_WRAP = 4 / 3           # 96 dpi raw bytes against a 72 dpi wrap
RATIO_TOLERANCE = 0.02


@dataclass
class Hypothesis:
    rule: str
    title: str
    status: str
    buckets: list[str]
    track: str
    evidence: list[str]
    needed: list[str] = field(default_factory=list)
    next_checks: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.evidence:
            raise ValueError(f"{self.rule}: a hypothesis without evidence is not allowed")
        bad = [b for b in self.buckets if b not in S.ROOT_CAUSES]
        if bad:
            raise ValueError(f"{self.rule}: not a case-tool root cause: {bad}")
        for t in self.track.replace(" or ", ",").split(","):
            if t.strip() not in S.TRACKS + ("none",):
                raise ValueError(f"{self.rule}: not a track: {t}")


@dataclass
class Context:
    env: str
    job: str
    recs: list[Rec]                      # every record of the environment file
    job_recs: list[Rec]
    summary: dict[str, Any] | None
    stored: dict[str, Any] | None
    claim_doc_type: str | None = None
    expect_model: str | None = None
    expect_family: str | None = None
    against: dict[str, Any] | None = None   # summary of a second job to compare page sizes with
    other_envs: dict[str, list[Rec]] = field(default_factory=dict)
    _fleet: list[dict[str, Any]] | None = None

    @property
    def fleet(self) -> list[dict[str, Any]]:
        if self._fleet is None:
            self._fleet = [summarise(filter_job(self.recs, jid), jid) for jid in known_job_ids(self.recs)]
        return self._fleet


def needed_for(*buckets: str) -> list[str]:
    return [f"{b}: {S.EVIDENCE_NEEDED[b]}" for b in buckets]


# ------------------------------------------------------------------------------------------------- rules
def rule_claim_mismatch(c: Context) -> Hypothesis | None:
    s = c.summary
    if not c.claim_doc_type or s is None or not s["doc_type"]:
        return None
    if s["doc_type"] == c.claim_doc_type:
        return None
    return Hypothesis(
        "R02", "the job id may belong to another document than the one reported", SUPPORTED, ["data_gt"], "none",
        [f"logged doc_type is '{s['doc_type']}', the report describes '{c.claim_doc_type}'",
         "the log cannot show the document itself, so this is a mismatch of metadata only"],
        needed_for("data_gt"),
        ["fetch the original from the original-document store by job id; hash it; check that it shows the reported field",
         "ask the reporter for the file and for the id copied from the response of the call (not retyped)"])


def rule_truncated_validator(c: Context) -> Hypothesis | None:
    s = c.summary
    if s is None:
        return None
    trunc_roles = {role: v["categories"].get("truncated_output", 0) for role, v in s["v3"].items() if v["categories"].get("truncated_output")}
    usage_len = [u for u in s["reasoning_usage"] if u["finish"] == "length"]
    if not trunc_roles and not usage_len:
        return None
    evidence = []
    for role, n in sorted(trunc_roles.items()):
        total = s["v3"][role]["ok"] + len(s["v3"][role]["failed"])
        evidence.append(f"{n} of {total} segments of '{role}' failed with a truncated-output error (the [V3] FAILED line)")
    for u in usage_len[:1]:
        evidence.append(f"[LLM] reasoning usage line: effort={u['effort']} total_budget={u['budget']} reasoning={u['reasoning']} "
                        f"output={u['output']} finish={u['finish']}: hidden reasoning used the whole completion budget")
    val_lanes = [row for row in s["lanes"] if row["kind"] == "validator" and row["lane"] == "primary"]
    if val_lanes:
        evidence.append(f"lane_validator_completed (primary) field_count={val_lanes[0]['field_count']}; "
                        f"the lane event ended with status={val_lanes[0]['status']} although its segments failed")
    if s["validation"]:
        v = s["validation"]
        evidence.append(f"confidence: HIGH={v['high']} LOW={v['low']} of {v['total']}")
    if c.stored and c.stored["saved"]:
        evidence.append(f"stored result: validator_value is null for {c.stored['validator_value_null']} of {c.stored['fields']} fields; "
                        f"primary fields non-null: {c.stored['non_null']}")
    evidence.append(f"pipeline_completed status={s['pipeline_status']} failed_step_count={s['failed_step_count']}: the job did not fail")
    status = SUPPORTED if trunc_roles and usage_len else PARTIAL
    return Hypothesis(
        "R03", "the reasoning validator ran out of output budget, so its values are empty and confidence is LOW", status,
        ["config", "code", "model"], "accuracy or defect", evidence,
        needed_for("config", "code")[:2] + ["not the comparator: a null validator value is the symptom, not the cause"],
        ["read the deployed feature config (read-only snapshot): validator model and reasoning effort for this form",
         "compare effort and budget with the number of fields in the validator call (low 8000, medium 20000, high 40000 completion tokens)",
         "reproduce on the deployed config with the original bytes; an effort or model change is accuracy, a budget constant is code with a failing test"])


def rule_silent_segment_failure(c: Context) -> Hypothesis | None:
    s = c.summary
    if s is None:
        return None
    rows = []
    cats: Counter[str] = Counter()
    for role, v in sorted(s["v3"].items()):
        failed_cats = {k: n for k, n in v["categories"].items() if k != "truncated_output"}
        if failed_cats:
            rows.append((role, sorted(v["failed"]), failed_cats))
            cats.update(failed_cats)
    if not rows:
        return None
    evidence = [f"'{role}': segment(s) {', '.join(segs)} failed ({', '.join(f'{k} x{n}' for k, n in cat.items())}); a failed segment returns no fields"
                for role, segs, cat in rows]
    errs = {role: r["errors"] for role, r in s["llm"].items() if r["errors"]}
    for role, e in sorted(errs.items()):
        evidence.append(f"llm_call_completed status=error for '{role}': " + ", ".join(f"{k} x{n}" for k, n in sorted(e.items())))
    evidence.append(f"pipeline_completed status={s['pipeline_status']} failed_step_count={s['failed_step_count']}; "
                    f"api result statuses end with '{s['result_statuses'][-1] if s['result_statuses'] else 'n/a'}': the job does not report the failure")
    if c.stored and c.stored["saved"]:
        evidence.append(f"stored result: {c.stored['null']} of {c.stored['fields']} fields are null (counts only)")
    extraction_lane = [row for row in s["lanes"] if row["kind"] == "extraction" and row["lane"] == "primary"]
    if extraction_lane:
        evidence.append(f"lane field_count={extraction_lane[0]['field_count']}: this count depends on the profile (with contract-model "
                        "normalisation it stays full, without it it drops); use it as a hint only, not as proof either way")
    buckets: list[str] = []
    for cat in cats:
        for b in {"rate_limit": ["infra"], "timeout": ["infra"], "connection": ["infra"], "server_error": ["infra"],
                  "bad_request": ["code", "infra"]}.get(cat, ["unknown"]):
            if b not in buckets:
                buckets.append(b)
    return Hypothesis(
        "R04", "a segment failed, was swallowed, and the job ended done with empty fields", SUPPORTED, buckets,
        "defect or none" if "code" in buckets else "none", evidence, needed_for(*[b for b in buckets if b != "unknown"][:2]) or needed_for("unknown"),
        ["look at the failure category per segment; check whether the same segment fails on a repeat of the original",
         "check whether other jobs in the same window show the same category (a provider window) or only this job (input or code)",
         "read the stored result: which fields are null and are they all inside the failed segment's region"])


def rule_retry_storm(c: Context) -> Hypothesis | None:
    jobs = [j for j in c.fleet]
    affected = [j for j in jobs if j["retries"]]
    if not affected:
        return None
    total = sum(len(j["retries"]) for j in affected)
    types: Counter[str] = Counter(r["error_type"] for j in affected for r in j["retries"])
    t0 = min(r.ts_ms for r in c.recs)
    window_start = min(j["first_ts_ms"] + int(1000 * min(r["t"] for r in j["retries"])) for j in affected)
    window_end = max(j["first_ts_ms"] + int(1000 * max(r["t"] for r in j["retries"])) for j in affected)
    share = len(affected) / len(jobs)
    exhausted = sum(1 for j in jobs for v in j["v3"].values() for k, n in v["categories"].items() if k in ("rate_limit", "timeout", "connection", "server_error") for _ in range(n))
    evidence = [f"{len(affected)} of {len(jobs)} jobs in this file have llm_retry events ({100 * share:.0f}%); {total} retry events: "
                + ", ".join(f"{k} x{n}" for k, n in sorted(types.items())),
                f"retries fall between {(window_start - t0) / 1000:.0f} s and {(window_end - t0) / 1000:.0f} s from the first record of the file"]
    if exhausted:
        evidence.append(f"{exhausted} segment(s) used all {S.LLM_MAX_RETRIES} attempts and failed")
    if c.summary and c.summary["retries"]:
        evidence.append(f"this job: {len(c.summary['retries'])} retry events, retry_count max "
                        f"{max((r['retry_count_max'] for r in c.summary['llm'].values()), default=0)} (cumulative per lane)")
    elif c.summary:
        evidence.append("this job: no retries")
    pattern = len(affected) >= STORM_MIN_JOBS and share >= STORM_MIN_SHARE
    own = bool(c.summary and c.summary["retries"])
    if not pattern:
        evidence.append(f"[demo] fewer than {STORM_MIN_JOBS} jobs or under {int(STORM_MIN_SHARE * 100)}% of the file: not a pattern")
    if pattern and not own:
        evidence.append("the window exists in this file, but this job has no retry: the window does not explain this job")
    return Hypothesis(
        "R05", "retries across several jobs at once: a rate-limit or provider window, not the document", SUPPORTED if (pattern and own) else PARTIAL,
        ["infra"], "none", evidence, needed_for("infra") + ["the provider side is not logged (route, proxy queueing, status detail): the logs show the class name only"],
        ["rerun the reporter's document later and record the window; N of N repeats is the proof",
         "count the share of documents with a retry in the window (the workspace gate allows at most 5 percent)",
         "wording: not caused by a change in our code or configuration; do not write 'the provider is at fault' unless confirmed"])


def rule_queue_backlog(c: Context) -> Hypothesis | None:
    s = c.summary
    if s is None or s["queue_wait_s"] is None or s["pipeline_s"] is None:
        return None
    waits = sorted(j["queue_wait_s"] for j in c.fleet if j["queue_wait_s"] is not None)
    evidence = [f"queue_wait_s={s['queue_wait_s']:.1f} against pipeline_s={s['pipeline_s']:.1f} for this job",
                f"fleet in this file: {len(waits)} jobs, median queue wait {waits[len(waits) // 2]:.1f} s, max {waits[-1]:.1f} s"]
    longer = sum(1 for j in c.fleet if j["queue_wait_s"] is not None and j["pipeline_s"] is not None and j["queue_wait_s"] > j["pipeline_s"])
    evidence.append(f"{longer} of {len(c.fleet)} jobs waited longer than they ran")
    ordered = [j["queue_wait_s"] for j in sorted(c.fleet, key=lambda j: j["first_ts_ms"]) if j["queue_wait_s"] is not None]
    rising = sum(1 for a, b in zip(ordered, ordered[1:]) if b >= a)
    evidence.append(f"queue wait rises from job to job in {rising} of {max(len(ordered) - 1, 0)} steps (by creation order)")
    if s["queue_wait_s"] <= s["pipeline_s"]:
        return None
    pattern = len(ordered) > 3 and rising >= 0.7 * (len(ordered) - 1)
    return Hypothesis(
        "R06", "the job waited for a worker: capacity, not the model", SUPPORTED if pattern else PARTIAL, ["infra"], "none", evidence,
        needed_for("infra") + ["worker count, autoscaling and broker depth are platform telemetry, not application events"],
        ["ask the platform owner for worker count and queue depth in the window",
         "confirm the pipeline time itself is normal (compare with other jobs)",
         "do not tune prompts or models for a queueing symptom"])


def rule_saturation(c: Context) -> Hypothesis | None:
    s = c.summary
    if s is None or not s["llm"]:
        return None
    if s["wait_share"] < WAIT_SHARE_MIN or s["sem_max_s"] < SEM_MAX_MIN_S:
        return None
    ok_calls = sum(r["ok"] for r in s["llm"].values())
    sem_sum = sum(r["sem_sum"] for r in s["llm"].values())
    rate_sum = sum(r["rate_sum"] for r in s["llm"].values())
    evidence = [f"waiting (semaphore + rate limiter) is {100 * s['wait_share']:.0f}% of the summed duration of {ok_calls} calls "
                f"[demo threshold {int(WAIT_SHARE_MIN * 100)}%]",
                f"semaphore wait total {sem_sum:.1f} s, largest {s['sem_max_s']:.1f} s; rate-limiter wait total {rate_sum:.1f} s",
                f"the code's documented defaults: {S.LLM_MAX_CONCURRENT} in-flight requests and {S.LLM_RATE_LIMIT_RPM} per minute per process, "
                f"{S.MAX_CONCURRENT_SEGMENTS} segments at once per lane; deployed values can differ"]
    return Hypothesis(
        "R07", "model calls queued on the per-process limits: the latency is queueing, not model speed", SUPPORTED, ["infra", "config"], "none",
        evidence, needed_for("infra"),
        ["read the deployed limits (environment variables of the worker release) before comparing latency",
         "compare with a quiet period of the same form; provider time is about duration_s minus both waits (derived, not logged)",
         "never compare this run with a run at another concurrency (page 7)"])


def _signature(s: dict[str, Any]) -> tuple[Any, ...]:
    return (tuple(n for n in s["event_names"] if n.startswith("lane_")), tuple(sorted(s["pipeline_dims"])))


def rule_build_skew(c: Context) -> Hypothesis | None:
    jobs = [j for j in c.fleet if j["pipeline_dims"]]
    groups: dict[tuple[Any, ...], list[dict[str, Any]]] = {}
    for j in jobs:
        groups.setdefault(_signature(j), []).append(j)
    if len(groups) < 2:
        return None
    ordered = sorted(jobs, key=lambda j: j["first_ts_ms"])
    shape_index = {sig: i for i, sig in enumerate(sorted(groups, key=lambda sig: min(j["first_ts_ms"] for j in groups[sig])))}
    sequence = [shape_index[_signature(j)] for j in ordered]
    changes = sum(1 for a, b in zip(sequence, sequence[1:]) if a != b)
    evidence = [f"{len(jobs)} jobs in this file fall into {len(groups)} shapes of events"]
    base = None
    for sig in sorted(groups, key=lambda sig: shape_index[sig]):
        members = groups[sig]
        lanes = "with lane_* events" if sig[0] else "no lane_* events"
        evidence.append(f"shape {shape_index[sig] + 1}: {len(members)} jobs ({lanes}; pipeline_completed has {len(sig[1])} fields)")
        base = base or sig
    first_sig, last_sig = (sorted(groups, key=lambda sig: shape_index[sig])[0], sorted(groups, key=lambda sig: shape_index[sig])[-1])
    missing = sorted(set(last_sig[1]) - set(first_sig[1]))
    if missing:
        evidence.append("pipeline_completed fields only in the newer shape: " + ", ".join(missing[:6]) + (" ..." if len(missing) > 6 else ""))
    evidence.append(f"the shape changes {changes} time(s) over the jobs in creation order" + (": one change point" if changes == 1 else ""))
    if c.summary:
        evidence.append(f"this job is in shape {shape_index[_signature(c.summary)] + 1}" if c.summary["pipeline_dims"] else "this job has no pipeline_completed event")
    small = min(len(m) for m in groups.values()) < SKEW_MIN_JOBS_PER_SHAPE
    return Hypothesis(
        "R08", "jobs in one file were run by different builds (build skew or a deployment in the window)", PARTIAL if (small or changes > 1) else SUPPORTED,
        ["infra"], "none", evidence,
        needed_for("infra") + ["the logs show the shape of the output, not which image ran: image history of the API and worker releases is needed"],
        ["list the image tags of the API and the worker release and the time each was deployed (no live pod access in the sandbox)",
         "compare the change point with the deployment times; the stored result keys decide what the API can return",
         "redeploying both releases from one image needs access and approval: ask, do not do"])


def rule_cold_start(c: Context, ph_events: list[dict[str, Any]], expected: str) -> Hypothesis | None:
    """Port of summarise_model_events (ocr_eval_projects ekyc_checks.py): the model named in events, config loads per container."""
    models: Counter[str] = Counter()
    containers: dict[str, list[int]] = {}
    loads = []
    for e in ph_events:
        msg = str(e.get("message", ""))
        m = re.search(r'"primary_model"\s*:\s*"([^"]+)"', msg)
        stream = str(e.get("logStreamName", ""))[-8:]
        if m:
            models[m.group(1)] += 1
            containers.setdefault(stream, []).append(int(e["timestamp"]))
        if "getAppConfig resp content" in msg:
            loads.append({"container": stream, "ts": int(e["timestamp"]), "has_expected": expected in msg})
    total = sum(models.values())
    verdict = "NO_EVENTS" if total == 0 else "MODEL_CONFIRMED" if models.get(expected, 0) == total else "MIXED" if models.get(expected, 0) else "OTHER_MODEL"
    if verdict == "MODEL_CONFIRMED":
        return None
    evidence = [f"verdict {verdict}: primary_model events {dict(sorted(models.items()))} (expected '{expected}')",
                f"{len(loads)} config-load lines for {len(containers)} containers that served events"]
    stale = [l for l in loads if not l["has_expected"] and l["container"] in containers]
    if stale:
        evidence.append(f"{len(stale)} container(s) loaded a config without the expected model and still served "
                        f"{sum(len(containers[l['container']]) for l in stale)} event(s): " + ", ".join(sorted(l["container"] for l in stale)))
    fresh = [l for l in loads if l["has_expected"]]
    evidence.append(f"{len(fresh)} container(s) loaded a config that names the expected model")
    if verdict == "NO_EVENTS":
        return Hypothesis("R09", "no primary_model event in the window: the arm cannot be judged", PARTIAL, ["unknown"], "none", evidence,
                          needed_for("unknown"), ["widen the window; check that logs are shipped at all; do not count the arm"])
    return Hypothesis(
        "R09", "the expected model did not serve every request: config is read once per warm container", SUPPORTED if stale else PARTIAL,
        ["infra"], "none", evidence, needed_for("infra") + ["a deployed config version proves nothing about the model a container used"],
        ["force cold starts or wait for them, then run the model check again until the verdict is MODEL_CONFIRMED",
         "do not count an arm whose events never name the intended model: the outputs differ by noise only",
         "record the container ids (8-character stream suffix) and first/last event times"])


def rule_family(c: Context) -> Hypothesis | None:
    s = c.summary
    if s is None or not c.expect_family:
        return None
    wrong = []
    for role, r in sorted(s["llm"].items()):
        if "validator" not in role:
            continue
        if c.expect_family not in r["families"]:
            wrong.append(f"role '{role}': model_family {'/'.join(r['families'])}, expected {c.expect_family}; reasoning_effort "
                         f"{'/'.join(r['efforts']) or 'absent'}")
    if not wrong:
        return None
    return Hypothesis("R11", "a model is routed to another family than intended (the family is chosen by model-name prefix)", SUPPORTED, ["code"],
                      "defect", wrong + [f"model names seen: {', '.join(sorted({m for r in s['llm'].values() for m in r['models']}))}",
                                         "the prefix list is in the service; a name outside it takes the non-reasoning path and no effort is sent"],
                      needed_for("code"), ["check the model name against the prefix list in the service; add the prefix with a unit test; push the feature config after merge"])


def rule_worker_died(c: Context) -> Hypothesis | None:
    s = c.summary
    if s is None:
        return None
    ev = []
    if s["worker_retry_number"]:
        ev.append(f"worker_started with retry_number {s['worker_retry_number']}")
    if s["recovery_lines"]:
        ev.append(f"{s['recovery_lines']} recovery line(s) ('previous worker presumed dead' / 'exhausted')")
    if "stale" in s["result_statuses"]:
        ev.append("api_result_completed result_status 'stale'")
    if not ev:
        return None
    return Hypothesis("R12", "a worker died mid-job (out of memory or eviction) and the job was re-run or marked", SUPPORTED if len(ev) > 1 else PARTIAL,
                      ["infra"], "none", ev, needed_for("infra"),
                      ["check the memory values in the [LLM_TRACE] lines of the earlier attempt", "ask the platform owner for pod restarts in the window",
                       f"the worker re-claims a started job after {int(S.STALE_STARTED_THRESHOLD_S)} s; the API calls a pending job stuck after {S.STALE_JOB_THRESHOLD_S} s: two mechanisms"])


def rule_pipeline_failed(c: Context) -> Hypothesis | None:
    s = c.summary
    if s is None or not ((s["failed_step_count"] or 0) > 0 or s["pipeline_status"] == "error" or s["worker_failed"]):
        return None
    ev = [f"pipeline_completed status={s['pipeline_status']} failed_step_count={s['failed_step_count']}",
          f"worker_failed events: {s['worker_failed']}; dynamodb_job_error events: {s['job_error_events']}"]
    if c.stored and c.stored["saved"]:
        ev.append(f"stored result pipelineErrors: {c.stored['pipeline_errors']} (the API response does not expose pipelineErrors on develop)")
    return Hypothesis("R13", "a pipeline step failed", SUPPORTED, ["code", "infra"], "defect", ev, needed_for("code"),
                      ["read the stored error in the job record; the failing step id is in the feature_completed event with status=error"])


def rule_lane_b_empty(c: Context) -> Hypothesis | None:
    s = c.summary
    if s is None or not s["merge"] or not s["merge"]["override"] or s["merge"]["non_null"]:
        return None
    ev = [f"lane_merge_completed: overlay_non_null_count 0 of override_field_count {s['merge']['override']}: Lane B delivered nothing for its scope"]
    if "lane_b_crop_error" in s["text_warnings"]:
        ev.append("'[Extraction] Lane B crop error' warning present: null Lane B results do not clear Lane A for the protected fields")
    return Hypothesis("R14", "Lane B returned nothing for its fields; the merge kept Lane A", PARTIAL, ["code", "config", "crop_region"], "defect", ev,
                      needed_for("code"), ["read the Lane B [Segmenter] line (custom regions, page size) and its segment lines",
                                           "if the crop ran and returned null, a failing unit test on the base branch is the proof for code"])


def rule_harness_wrap(c: Context) -> Hypothesis | None:
    s, o = c.summary, c.against
    if s is None or o is None:
        return None
    a = [x for x in s["segmenter"] if x["kind"] == "grid"]
    b = [x for x in o["segmenter"] if x["kind"] == "grid"]
    if not a or not b:
        return None
    ratio = b[0]["page"][0] / a[0]["page"][0]
    if abs(ratio - 1.0) < 0.005:
        return None
    ev = [f"[Segmenter] page size: this job {a[0]['page'][0]}x{a[0]['page'][1]}, the other job {b[0]['page'][0]}x{b[0]['page'][1]} "
          f"(width ratio {ratio:.3f})"]
    near = abs(ratio - RATIO_WRAP) <= RATIO_TOLERANCE * RATIO_WRAP
    ev.append("the ratio matches 96/72 = 1.333: consistent with a 72 dpi wrap of an image that production opens at 96 dpi" if near
              else f"the ratio is not 1.333 (within {int(RATIO_TOLERANCE * 100)}%): the input path or dpi differs for another reason")
    if c.stored and c.stored["saved"] and o.get("stored"):
        ev.append(f"stored results: null fields {c.stored['null']} here, {o['stored']['null']} in the other job (counts only)")
    return Hypothesis("R10", "the two runs did not see the same pixels: an input-path difference, not (yet) a model difference",
                      SUPPORTED if near else PARTIAL, ["unknown"], "none", ev,
                      ["not a product bucket: until a production-faithful rerun exists the honest label is unknown, and 'model' is not supported"],
                      ["rerun the harness with the original bytes at the production page size (page size in the [Segmenter] line is the check)",
                       "compare small-mark reads only after the page sizes match"])


def rule_degraded(c: Context) -> Hypothesis | None:
    s = c.summary
    if s is None:
        return None
    ev = []
    if s["review"] and s["review"]["status"] == "error":
        ev.append("review_images_completed status=error: review images are missing, values are not affected")
    if s["bbox"] and s["bbox"].get("missed_count"):
        ev.append(f"bbox_detection_completed missed_count={s['bbox']['missed_count']}: some LOW fields have no review box")
    if s["dpi_halved_lines"]:
        ev.append(f"{s['dpi_halved_lines']} '[Segmenter] ... retry at dpi/2' line(s): an oversized page was rendered at half the dpi")
    if s["fallback_lines"]:
        ev.append("'[Segmenter] FALLBACK' line: the split-A4 stitching path ran")
    if not ev:
        return None
    return Hypothesis("R15", "a degraded step that does not fail the job", PARTIAL, ["unknown"], "none", ev, [],
                      ["decide whether it matters for the report: review boxes and dpi can change reads, the job still says done"])


RULES = (rule_claim_mismatch, rule_truncated_validator, rule_silent_segment_failure, rule_retry_storm, rule_queue_backlog,
         rule_saturation, rule_build_skew, rule_harness_wrap, rule_family, rule_worker_died, rule_pipeline_failed, rule_lane_b_empty, rule_degraded)
ORDER = {"R02": 0, "R03": 1, "R04": 2, "R13": 3, "R14": 4, "R12": 5, "R05": 6, "R06": 7, "R07": 8, "R08": 9, "R10": 10, "R11": 11, "R09": 12, "R15": 13}


# ------------------------------------------------------------------------------------------------- driver
def diagnose(data, job: str | None, env: str | None, claim_doc_type: str | None = None, expect_model: str | None = None,
             expect_family: str | None = None, against: str | None = None, against_env: str | None = None) -> dict[str, Any]:
    """Run every rule. Returns the plain-data result used by the report and the tests."""
    intake = data.intake
    env = env or intake.get("env") or "dev"
    if intake.get("kind") == "ph":
        expected = expect_model or intake.get("expected_model")
        events = data.envs.get(env, [])
        ctx = Context(env, "", [], [], None, None)
        h = rule_cold_start(ctx, events, expected) if expected else None
        return {"kind": "ph", "env": env, "job": None, "found": True, "hypotheses": [h] if h else [], "checked": ["R09"], "expected_model": expected,
                "events": len(events)}
    job = job or intake.get("job_id")
    claim = claim_doc_type or intake.get("claimed_doc_type")
    recs = load_records(data.envs.get(env, []))
    job_recs = filter_job(recs, job) if job else []
    if not job_recs:
        elsewhere = {}
        for other, events in data.envs.items():
            if other != env and filter_job(load_records(events), job or "\0"):
                elsewhere[other] = len(filter_job(load_records(events), job))
        return {"kind": "job", "env": env, "job": job, "found": False, "elsewhere": elsewhere, "env_jobs": len(known_job_ids(recs)),
                "searched": sorted(data.envs), "stored_found": find_record(data.jobs.get(env, []), job or "") is not None, "hypotheses": [],
                "checked": ["R01"], "claim": claim}
    summary = summarise(job_recs, job)
    stored = stored_counts(find_record(data.jobs.get(env, []), job)) if data.jobs.get(env) is not None else None
    other = None
    if against:
        aenv = against_env or env
        arecs = filter_job(load_records(data.envs.get(aenv, [])), against)
        if arecs:
            other = summarise(arecs, against)
            other["stored"] = stored_counts(find_record(data.jobs.get(aenv, []), against))
    ctx = Context(env, job, recs, job_recs, summary, stored, claim, expect_model, expect_family, other)
    hyps = [h for h in (rule(ctx) for rule in RULES) if h]
    hyps.sort(key=lambda h: (h.status != SUPPORTED, ORDER.get(h.rule, 99)))
    return {"kind": "job", "env": env, "job": job, "found": True, "hypotheses": hyps, "checked": [r.__name__.replace("rule_", "") for r in RULES],
            "claim": claim, "summary": summary, "stored": stored, "unbound": unbound_count(recs)}


def conclusion(result: dict[str, Any]) -> tuple[str, int]:
    if not result["found"]:
        if result.get("elsewhere"):
            return (f"NO TRACE in '{result['env']}' but found in '{sorted(result['elsewhere'])[0]}': a wrong environment is a lookup problem, "
                    "not a cause; trace again there"), EXIT_INCONCLUSIVE
        return "NO TRACE: nothing to classify", EXIT_INCONCLUSIVE
    supported = [h for h in result["hypotheses"] if h.status == SUPPORTED]
    if supported:
        return f"{len(supported)} SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence", EXIT_OK
    if result["hypotheses"]:
        return "NOT ENOUGH EVIDENCE: only PARTIAL hypotheses; no bucket", EXIT_INCONCLUSIVE
    return "NO RED FLAGS in the logs. This does not clear the report: a wrong value with a clean trace needs the original, the config snapshot and a reproduction", EXIT_OK


def render_result(result: dict[str, Any]) -> str:
    out = [f"DETECT: hypotheses from the evidence in the logs (candidates, never verdicts)\n{SIM_NOTICE}"]
    if result["kind"] == "ph":
        out.append(f"PH-shaped logs (no job id), environment {result['env']}, {result['events']} events, expected model '{result['expected_model']}'")
    else:
        out.append(f"job: {result['job'] or '(none given)'}   environment: {result['env']}   claim: doc_type={result.get('claim') or 'not given'}")
    out.append("Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.")
    if not result["found"]:
        out += ["", S.NOT_FOUND_TEXT.format(job=result["job"], env=result["env"])]
        if result["elsewhere"]:
            for other, n in sorted(result["elsewhere"].items()):
                out.append(f"FOUND in '{other}' ({n} records): the report named '{result['env']}'; this is a lookup problem, not a cause")
            out.append("next: rerun the trace with --env " + sorted(result["elsewhere"])[0] + "; record the real environment in the case")
        else:
            out.append(f"searched {', '.join(result['searched'])}: no record of this id in any of them")
            out.append(f"'{result['env']}' holds {result['env_jobs']} other job id(s), so log shipping worked; the id is old, mistyped or from elsewhere")
            out.append("stored job record: " + ("found" if result["stored_found"] else S.RESULT_NOT_FOUND_TEXT))
            out += ["possible explanations (none can be shown from here): logs expired (no documented period), job record expired, wrong id, "
                    "another account or region",
                    "next: ask the reporter to copy the id from the response of the call and to name the environment and the time;",
                    "      if the document is still available, run it again on UAT and record the NEW job id as the evidence"]
    for i, h in enumerate(result["hypotheses"], 1):
        out += ["", f"[{i}] {h.rule}  {h.status}  {h.title}",
                f"    candidates (root_cause): {', '.join(h.buckets)}   track: {h.track}", "    evidence:"]
        out += [f"      - {line}" for line in h.evidence]
        if h.needed:
            out.append("    still needed before a bucket is written:")
            out += [f"      - {line}" for line in h.needed]
        if h.next_checks:
            out.append("    next checks:")
            out += [f"      - {line}" for line in h.next_checks]
    if result["found"] and result["kind"] == "job":
        fired = {h.rule for h in result["hypotheses"]}
        out += ["", f"rules with no evidence for this job: {len(result['checked']) - len(fired)} of {len(result['checked'])}"]
    text, _ = conclusion(result)
    out += ["", f"CONCLUSION: {text}"]
    if any(h.status == SUPPORTED for h in result["hypotheses"]):
        out.append("Record in the case: the candidates as a hypothesis, the evidence lines, and 'bucket not yet written' until the proof exists.")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 supported hypothesis or no red flags, 3 inconclusive, 2 bad usage.")
    add_source_args(parser)
    parser.add_argument("--job")
    parser.add_argument("--env")
    parser.add_argument("--claim-doc-type", help="the form the reporter describes")
    parser.add_argument("--expect-model", help="PH logs: the model the arm should have used")
    parser.add_argument("--expect-family", choices=("gpt4", "reasoning", "gemini"), help="the family the validator should run in")
    parser.add_argument("--against", help="a second job id whose [Segmenter] page size is compared (harness against production)")
    parser.add_argument("--against-env")
    args = parser.parse_args(argv)
    try:
        data = load_source(args.scenario, args.logs, args.seed)
    except ValueError as exc:
        print(f"error: {exc}")
        return EXIT_USAGE
    against, against_env = args.against, args.against_env
    if not against and data.intake.get("compare"):
        against, against_env = data.intake["compare"]["job_id"], data.intake["compare"]["env"]
    result = diagnose(data, args.job, args.env, args.claim_doc_type, args.expect_model, args.expect_family, against, against_env)
    print(render_result(result))
    return conclusion(result)[1]


if __name__ == "__main__":
    raise SystemExit(main())
