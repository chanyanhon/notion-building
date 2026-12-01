"""p95 by nearest rank, and the effect of concurrency and the rate limit on it (SIMULATION).

Part 1, nearest rank: index = max(0, ceil(p / 100 * n) - 1) on the sorted values, as in the repository's timing helper
(``nearest_rank`` in ocr_eval_mlflow ``tracking/metrics.py``). No interpolation. With n <= 20 the 95th percentile IS the
maximum or the second largest value: that is why 5 documents per form can only be directional.

Part 2, a small queue simulation of the process-wide limits of the service client (``routing.py``):

* a token bucket (capacity = rpm, refill rpm / 60 per second, one token per call attempt, starts full), served first
  come first served;
* a semaphore of ``slots`` in-flight calls (default 5);
* a per-document cap of ``segment_batch`` calls in flight (default 4).

Each document issues ``calls_per_doc`` calls. A call waits for a token, then for a slot, then runs for its own latency.
The call latency never changes in this simulation, yet the document latency (and its p95) rises with the number of
documents in flight: that is queueing, not a slower model. The simulation is a teaching model: it ignores retries, the
overlap structure of lanes and validators (see ``pipeline_calc.py``) and the fleet (the limiter is per process, so
more pods multiply the ceiling).
"""

from __future__ import annotations

import heapq
from dataclasses import dataclass
from math import ceil
from typing import Sequence

import routing as R
from common import nearest_rank, seeded
from pipeline_calc import lognormal


def rank_for(n: int, percentile: float) -> int:
    """1-based rank used by nearest rank: max(1, ceil(p / 100 * n))."""
    return max(1, ceil(percentile / 100 * n))


@dataclass
class QueueResult:
    n_docs: int
    calls_per_doc: int
    rpm: float
    slots: int
    seg_cap: int
    latencies: list[float]
    mean_s: float
    p50_s: float
    p95_s: float
    max_s: float
    mean_limiter_wait_s: float
    mean_semaphore_wait_s: float
    makespan_s: float
    docs_per_minute: float
    call_latency_mean_s: float


def simulate_queue(n_docs: int, calls_per_doc: int, call_mean_s: float, call_sd_s: float,
                   rpm: float = R.DEFAULT_RATE_LIMIT_RPM, slots: int = R.DEFAULT_MAX_CONCURRENT,
                   seg_cap: int = R.DEFAULT_SEGMENT_BATCH, arrival_gap_s: float = 0.0, seed: int = 5) -> QueueResult:
    """Burst (gap 0) or spaced arrival of ``n_docs`` documents through the limiter and the semaphore."""
    bucket = R.TokenBucket(rpm)
    pool = R.SlotPool(slots)
    events: list[tuple[float, int, int, int]] = []
    seq = 0
    next_call = {}
    finish = {}
    arrival = {}
    for d in range(n_docs):
        arrival[d] = d * arrival_gap_s
        first = min(seg_cap, calls_per_doc)
        for i in range(first):
            heapq.heappush(events, (arrival[d], seq, d, i))
            seq += 1
        next_call[d] = first
        finish[d] = arrival[d]
    limiter_waits: list[float] = []
    sem_waits: list[float] = []
    while events:
        ready, _, d, i = heapq.heappop(events)
        granted = bucket.acquire(ready)
        start = pool.acquire(granted)
        duration = lognormal(seeded("queue", seed, d, i), call_mean_s, call_sd_s)
        end = pool.hold(start, duration)
        limiter_waits.append(granted - ready)
        sem_waits.append(start - granted)
        finish[d] = max(finish[d], end)
        if next_call[d] < calls_per_doc:
            heapq.heappush(events, (end, seq, d, next_call[d]))
            seq += 1
            next_call[d] += 1
    lat = [finish[d] - arrival[d] for d in range(n_docs)]
    makespan = max(finish.values()) if finish else 0.0
    return QueueResult(n_docs, calls_per_doc, rpm, slots, seg_cap, lat, sum(lat) / len(lat), nearest_rank(lat, 50),
                       nearest_rank(lat, 95), max(lat), sum(limiter_waits) / len(limiter_waits),
                       sum(sem_waits) / len(sem_waits), makespan, 60.0 * n_docs / makespan if makespan else 0.0,
                       call_mean_s)


def sweep_in_flight(counts: Sequence[int], calls_per_doc: int, call_mean_s: float, call_sd_s: float,
                    rpm: float = R.DEFAULT_RATE_LIMIT_RPM, slots: int = R.DEFAULT_MAX_CONCURRENT) -> list[QueueResult]:
    """Same call latency, more documents in flight at once."""
    return [simulate_queue(n, calls_per_doc, call_mean_s, call_sd_s, rpm, slots) for n in counts]


def ceiling_docs_per_minute(calls_per_doc: float, rpm: float = R.DEFAULT_RATE_LIMIT_RPM) -> float:
    """Sustained throughput ceiling of ONE process from the limiter alone: rpm / attempts per document (after the burst)."""
    return rpm / calls_per_doc
