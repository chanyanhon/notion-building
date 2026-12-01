"""Routing, effort, retry, rate limiter and semaphore rules, mirrored from the service LLM client.

Every rule below mirrors OCR_AWS/vision-document-ocr-service/app/pipeline/llm_service.py (read it, then
``tools/check_parity.py`` re-checks the constants and the family rule against a checkout). What is
SYNTHETIC here are the NAME PREFIXES: the service routes by real vendor prefixes; the demo uses
``gx`` (the JSON-object family), ``rx-small``, ``rx.``, ``rz`` ... (the reasoning family) so that no real
model name appears in this repository. The logic (lower-case, keep the part after the last ``/``,
``startswith``, unknown means default family) is the same.

Time in this module is VIRTUAL (seconds as floats), so the limiter and semaphore are deterministic.
"""

from __future__ import annotations

import heapq
import random
from dataclasses import dataclass, field
from typing import Any, Sequence

# ---------------------------------------------------------------- family routing (SYNTHETIC prefixes)

FAMILY_DEFAULT = "default"        # service label: the default, non-reasoning family (typed parse path)
FAMILY_REASONING = "reasoning"    # hidden reasoning, effort + completion budget, no temperature
FAMILY_JSON = "jsonmode"          # JSON-object mode, schema only as a prompt hint, no effort

JSON_MODE_PREFIX = "gx"
# Seven synthetic entries; the service tuple is longer and mixes dash, dot and series prefixes.
REASONING_PREFIXES = ("rx-small", "rx-tiny", "rx.", "rx-chat", "rz", "ro1", "ro3")
# A STALE table: the newest generation prefix ("rz") was never added. Used by failures.py.
STALE_REASONING_PREFIXES = ("rx-small", "rx-tiny", "rx.", "rx-chat", "ro1", "ro3")

VALID_EFFORTS = ("low", "medium", "high")
DEFAULT_EFFORT = "low"
# Hidden reasoning tokens AND output tokens share this budget (max_completion_tokens).
BUDGETS = {"low": 8_000, "medium": 20_000, "high": 40_000}
DEFAULT_BUDGET = 8_000  # fallback when the effort key is missing

# httpx timeouts of the service client (seconds); the harness uses its own request timeout.
TIMEOUTS = {"connect": 10.0, "read": 300.0, "write": 30.0, "pool": 5.0}
HARNESS_REQUEST_TIMEOUT_S = 120.0
HARNESS_MAX_RETRIES = 3

# Process-wide defaults (service settings); deployed values may differ and are not known to this demo.
DEFAULT_RATE_LIMIT_RPM = 60
DEFAULT_MAX_CONCURRENT = 5
DEFAULT_SEGMENT_BATCH = 4


def model_family(model: str, reasoning_prefixes: Sequence[str] = REASONING_PREFIXES,
                 json_prefix: str = JSON_MODE_PREFIX) -> str:
    """Family by prefix. Lower-case, keep the part after the last '/', JSON family first, then reasoning.

    An unknown name is NOT an error: it silently becomes the default family.
    """
    name = model.lower().split("/")[-1]
    if name.startswith(json_prefix):
        return FAMILY_JSON
    if any(name.startswith(p) for p in reasoning_prefixes):
        return FAMILY_REASONING
    return FAMILY_DEFAULT


def validate_effort(raw: str) -> str:
    """Lower-case and check against low / medium / high; anything else raises ValueError at construction."""
    effort = raw.lower()
    if effort not in VALID_EFFORTS:
        raise ValueError(f"reasoning_effort must be one of {VALID_EFFORTS}, got: {effort!r}")
    return effort


def effective_effort(call_effort: str | None, instance_effort: str | None = None) -> str:
    """Per-call argument, else the instance default, else 'low'; validated and lower-cased.

    The effective effort is computed for every call but only SENT to the reasoning family.
    """
    return validate_effort(call_effort or instance_effort or DEFAULT_EFFORT)


def budget_for(effort: str) -> int:
    """Completion budget (reasoning plus output tokens) per effort; unknown keys fall back to 8000."""
    return BUDGETS.get(effort, DEFAULT_BUDGET)


@dataclass(frozen=True)
class Request:
    """What the client would send for one call (parameters, not a network call)."""

    model: str
    family: str
    style: str                 # 'parse' | 'create_json_schema_strict' | 'create_json_object_with_hint'
    sent: dict[str, Any]       # parameters that go on the wire
    omitted: tuple[str, ...]   # parameters deliberately NOT sent
    effort_in_effect: str | None  # effort sent for the reasoning family; None otherwise


def build_request(model: str, call_effort: str | None = None, instance_effort: str | None = "low",
                  temperature: float = 0.0, structured: bool = True, enforce_schema: bool = False,
                  prefixes: Sequence[str] = REASONING_PREFIXES) -> Request:
    """Which parameters each family sends. Rules R2 and R7 of the service client.

    * default family: typed parse; temperature sent; no effort.
    * reasoning family: json_schema strict; effort and max_completion_tokens sent; temperature omitted.
    * JSON family: json_object plus a schema hint in the last user message; temperature sent; effort
      never sent; ``enforce_schema=True`` switches to strict json_schema (the service uses it for bbox).
    """
    if enforce_schema and not structured:
        raise ValueError("enforce_schema requires response_format")
    family = model_family(model, prefixes)
    effort = effective_effort(call_effort, instance_effort)
    if family == FAMILY_REASONING:
        sent: dict[str, Any] = {"reasoning_effort": effort, "max_completion_tokens": budget_for(effort)}
        if structured:
            sent["response_format"] = "json_schema(strict)"
        return Request(model, family, "create_json_schema_strict", sent, ("temperature",), effort)
    if family == FAMILY_JSON:
        if enforce_schema:
            return Request(model, family, "create_json_schema_strict",
                           {"temperature": temperature, "response_format": "json_schema(strict)"},
                           ("reasoning_effort", "max_completion_tokens"), None)
        sent = {"temperature": temperature}
        if structured:
            sent["response_format"] = "json_object + schema text hint"
        return Request(model, family, "create_json_object_with_hint", sent,
                       ("reasoning_effort", "max_completion_tokens"), None)
    sent = {"temperature": temperature}
    if structured:
        sent["response_format"] = "typed parse"
    return Request(model, family, "parse", sent, ("reasoning_effort", "max_completion_tokens"), None)


# ---------------------------------------------------------------- retry (3 attempts = 2 retries)

DEFAULT_MAX_ATTEMPTS = 3   # env LLM_MAX_RETRIES: the number of TOTAL attempts, so at most 2 retries
BASE_DELAY_S = 2.0
MAX_DELAY_S = 60.0
JITTER_S = 1.0
RETRYABLE = ("rate_limit", "timeout", "connection", "server_error")
# Everything else (bad request, unauthorized, unprocessable, truncated output) propagates at once.
NON_RETRYABLE = ("bad_request", "unauthorized", "unprocessable", "truncated")


def backoff_s(attempt: int, base: float = BASE_DELAY_S, cap: float = MAX_DELAY_S) -> float:
    """Deterministic part of the delay after failed attempt number ``attempt`` (1-based)."""
    return min(base * (2 ** (attempt - 1)), cap)


def retry_delay(attempt: int, rng: random.Random, retry_after: float | None = None) -> float:
    """Delay before the next attempt: backoff (or the Retry-After header value) plus uniform jitter."""
    first = retry_after if retry_after is not None else backoff_s(attempt)
    return first + rng.uniform(0, JITTER_S)


@dataclass(frozen=True)
class RetryResult:
    attempts: int
    retries: int
    delays: tuple[float, ...]
    final: str          # 'ok' or the last error kind
    immediate: bool     # True when a non-retryable error propagated without any delay

    @property
    def ok(self) -> bool:
        return self.final == "ok"

    @property
    def backoff_total_s(self) -> float:
        return sum(self.delays)


def run_with_retry(outcomes: Sequence[Any], rng: random.Random, max_attempts: int = DEFAULT_MAX_ATTEMPTS) -> RetryResult:
    """Replay the service retry loop over scripted outcomes.

    ``outcomes[i]`` is the result of attempt i+1: ``'ok'``, an error kind, or ``(kind, retry_after_s)``.
    Missing entries count as ``'ok'``. Loop: ``for attempt in 1..max_attempts``; a retryable error on the
    last attempt breaks out and re-raises; a non-retryable error raises at once with no delay.
    """
    delays: list[float] = []
    last = "ok"
    for attempt in range(1, max_attempts + 1):
        item = outcomes[attempt - 1] if attempt - 1 < len(outcomes) else "ok"
        kind, retry_after = (item if isinstance(item, tuple) else (item, None))
        if kind == "ok":
            return RetryResult(attempt, len(delays), tuple(delays), "ok", False)
        if kind not in RETRYABLE:
            return RetryResult(attempt, len(delays), tuple(delays), kind, True)
        last = kind
        if attempt >= max_attempts:
            break
        delays.append(retry_delay(attempt, rng, retry_after if kind == "rate_limit" else None))
    return RetryResult(max_attempts, len(delays), tuple(delays), last, False)


def worst_case_call_s(max_attempts: int = DEFAULT_MAX_ATTEMPTS, read_timeout_s: float = TIMEOUTS["read"]) -> float:
    """Upper bound for one call that times out every time: attempts x read timeout plus the minimum backoffs."""
    return max_attempts * read_timeout_s + sum(backoff_s(a) for a in range(1, max_attempts))


# ---------------------------------------------------------------- token bucket and semaphore (virtual time)

class TokenBucket:
    """Process-wide token bucket: capacity = rpm, refill = rpm / 60 per second, starts full.

    One token per call ATTEMPT. It sleeps the computed wait instead of rejecting, and the sleep happens while
    holding a lock, so waiting requests are served one after another (first come, first served).
    """

    def __init__(self, rpm: float = DEFAULT_RATE_LIMIT_RPM):
        self.capacity = float(rpm)
        self.rate = float(rpm) / 60.0
        self.tokens = float(rpm)
        self.last_refill = 0.0
        self.lock_free_at = 0.0

    def acquire(self, arrival: float) -> float:
        """Virtual time at which the call is granted its token (>= arrival)."""
        start = max(arrival, self.lock_free_at)
        self.tokens = min(self.capacity, self.tokens + (start - self.last_refill) * self.rate)
        self.last_refill = start
        end = start
        if self.tokens < 1.0:
            wait = (1.0 - self.tokens) / self.rate
            end = start + wait
            self.tokens = min(self.capacity, self.tokens + wait * self.rate)
            self.last_refill = end
        self.tokens -= 1.0
        self.lock_free_at = end
        return end


class SlotPool:
    """Process-wide semaphore of ``slots`` in-flight calls (default 5), in virtual time."""

    def __init__(self, slots: int = DEFAULT_MAX_CONCURRENT):
        if slots < 1:
            raise ValueError("slots must be at least 1")
        self._free = [0.0] * slots
        heapq.heapify(self._free)

    def acquire(self, ready: float) -> float:
        """Time at which a slot is free for a call that is ready at ``ready`` (the call holds it until release)."""
        return max(ready, self._free[0])

    def hold(self, start: float, duration: float) -> float:
        """Occupy the earliest slot from ``start`` for ``duration``; returns the finish time."""
        heapq.heappop(self._free)
        finish = start + duration
        heapq.heappush(self._free, finish)
        return finish


@dataclass
class CallTiming:
    """Waits of one call in the queue simulation (the service logs the two waits separately)."""

    arrival: float
    limiter_wait_s: float = 0.0
    semaphore_wait_s: float = 0.0
    finish: float = 0.0
    attempts: int = 1
    extra: dict[str, Any] = field(default_factory=dict)
