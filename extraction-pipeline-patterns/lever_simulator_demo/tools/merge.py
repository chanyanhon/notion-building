"""Merge semantics of the two-lane design, mirrored from the service (read at the time of writing).

Two different merges exist and they are easy to confuse:

* ``merge_segments``: inside ONE lane, several crops or bands are combined. The first non-null value
  in segment order wins; a field is null only if every segment returned null (``concat_fields``
  are joined with ' || ').
* ``override_fields``: ACROSS lanes. For the fields in scope the Lane B (overlay) value replaces the
  Lane A (base) value EVEN WHEN IT IS NULL, because Lane B is the trusted reader for those fields. The overlay
  must have returned the key. ``no_clear_fields`` are the fields of crops whose model call failed: for them
  only a non-null overlay value is applied, because a failed call is not "the cell is empty".

``legacy_override_fields`` is the older, non-null-only merge (a null overlay never replaces). The service
docstring says an experiment-side helper of an older repository still behaved that way; numbers measured
under it are not comparable with the current rule.

Each lane applies its OWN rules before the merge (see evaluate.py); a rule that exists only in the Lane A
bundle does nothing for a value that Lane B produced.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Iterable, Mapping, Sequence


@dataclass
class SegmentResult:
    """What one crop call returned: fields, or an error (then no fields)."""

    segment_id: str
    fields: dict[str, Any] = field(default_factory=dict)
    error: str | None = None


def merge_segments(results: Sequence[SegmentResult], concat_fields: Iterable[str] = ()) -> dict[str, Any]:
    """First non-null value wins; null only if every segment returned null; concat fields are joined."""
    concat = frozenset(concat_fields)
    merged: dict[str, Any] = {}
    null_only: set[str] = set()
    parts: dict[str, list[str]] = {}
    for result in results:
        for name, value in result.fields.items():
            if value is None:
                if name not in merged:
                    null_only.add(name)
                continue
            null_only.discard(name)
            if name in concat:
                text = str(value).strip()
                if text:
                    parts.setdefault(name, []).append(text)
            elif name not in merged:
                merged[name] = value
    for name in null_only:
        merged[name] = None
    for name, items in parts.items():
        if items:
            merged[name] = " || ".join(items)
    return merged


def fields_of_failed_crops(results: Sequence[SegmentResult], seg_field_map: Mapping[str, Sequence[str]],
                           scope: Sequence[str]) -> set[str]:
    """Fields (within ``scope``) whose crop returned an error. An unmapped failed crop protects the whole scope."""
    protected: set[str] = set()
    for result in results:
        if not result.error:
            continue
        crop_fields = seg_field_map.get(result.segment_id)
        if crop_fields is None:
            return set(scope)
        protected.update(name for name in crop_fields if name in scope)
    return protected


def override_fields(base: Mapping[str, Any], overlay: Mapping[str, Any], fields: Iterable[str], *,
                    no_clear_fields: Iterable[str] = ()) -> dict[str, Any]:
    """Current service merge: overlay replaces base for in-scope fields, null included, unless protected."""
    merged = dict(base)
    protected = set(no_clear_fields)
    for name in fields:
        if name not in overlay:
            continue
        value = overlay[name]
        if value is not None or name not in protected:
            merged[name] = value
    return merged


def legacy_override_fields(base: Mapping[str, Any], overlay: Mapping[str, Any], fields: Iterable[str]) -> dict[str, Any]:
    """Older merge: only non-null overlay values are applied. A wrong Lane A value survives a null Lane B."""
    merged = dict(base)
    for name in fields:
        if overlay.get(name) is not None:
            merged[name] = overlay[name]
    return merged


def explain_cell(base: Any, overlay: Any, in_scope: bool, crop_failed: bool, overlay_has_key: bool = True) -> tuple[Any, Any, str]:
    """(current result, legacy result, reason) for one cell. Used by the ``merge`` subcommand."""
    key = "f"
    scope = [key] if in_scope else []
    ov = {key: overlay} if overlay_has_key else {}
    current = override_fields({key: base}, ov, scope, no_clear_fields=[key] if crop_failed else [])[key]
    legacy = legacy_override_fields({key: base}, ov, scope)[key]
    if not in_scope:
        why = "field not in the override scope: Lane A value is never touched"
    elif not overlay_has_key:
        why = "Lane B did not return the key: base kept"
    elif overlay is None and crop_failed:
        why = "crop call failed: a null is not 'empty', Lane A kept"
    elif overlay is None:
        why = "Lane B is the trusted reader: its null replaces Lane A"
    else:
        why = "non-null Lane B value replaces Lane A"
    return current, legacy, why
