"""Reading CloudWatch-style events: parse, filter by job id, keep CloudWatch order.

The real trace tool (ocr_eval_projects/scripts/bugfix/trace_job.py) asks CloudWatch for every event whose text contains
the job id, sorts by the event timestamp in milliseconds, and keeps the message text. This module does the same on the
demo files. SIMULATION.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Iterable

import schema as S


@dataclass
class Rec:
    ts_ms: int
    stream: str
    raw: str                      # the message text exactly as stored
    data: dict[str, Any] | None   # parsed JSON record, or None when the line is not JSON

    @property
    def job_id(self) -> str | None:
        return self.data.get("job_id") if self.data else None

    @property
    def level(self) -> str:
        return self.data.get("level", "") if self.data else ""

    @property
    def logger(self) -> str:
        return self.data.get("logger", "") if self.data else ""

    @property
    def text(self) -> str:
        return str(self.data.get("message", "")) if self.data else self.raw

    @property
    def event(self) -> dict[str, Any] | None:
        ev = self.data.get("event") if self.data else None
        return ev if isinstance(ev, dict) else None

    @property
    def name(self) -> str | None:
        ev = self.event
        return ev.get("event_name") if ev else None


def load_records(events: Iterable[dict[str, Any]]) -> list[Rec]:
    """CloudWatch events to records, sorted by the millisecond timestamp (stable inside one millisecond)."""
    out: list[Rec] = []
    for item in events:
        raw = str(item.get("message", ""))
        try:
            data = json.loads(raw)
            if not isinstance(data, dict):
                data = None
        except ValueError:
            data = None
        out.append(Rec(int(item.get("timestamp", 0)), str(item.get("logStreamName", "")), raw, data))
    out.sort(key=lambda r: r.ts_ms)
    return out


def filter_job(records: Iterable[Rec], job_id: str) -> list[Rec]:
    """Every record whose text contains the job id (the filter pattern the real tool sends is the quoted id)."""
    return [r for r in records if job_id and job_id in r.raw]


def unbound_count(records: Iterable[Rec]) -> int:
    """Records written before a job id was bound: their job_id is a dash."""
    return sum(1 for r in records if r.job_id == S.UNBOUND_JOB_ID)


def events_text(records: Iterable[Rec]) -> str:
    """The events file the real tool writes: one message per line."""
    return "\n".join(r.raw for r in records)


def known_job_ids(records: Iterable[Rec]) -> list[str]:
    """Distinct job ids found in the records, in first-seen order (the dash is not an id)."""
    seen: dict[str, None] = {}
    for r in records:
        jid = r.job_id
        if jid and jid != S.UNBOUND_JOB_ID:
            seen.setdefault(jid, None)
    return list(seen)
