"""A small post-processing rule engine that mirrors the service's rule registry.

Each rule is a dict ``{"type": ..., "fields": [...] | None, "params": {...}}``. The engine runs the
list strictly in order and returns a new dict (the input is not changed). Semantics copied from
``postprocess_engine.py`` of the service repository (read at the time of writing):

* ``fields`` null means every key that is present; a rule only touches keys that already exist
  (the era rule writes its target field on purpose);
* an unknown rule type raises ``ValueError`` (a typo is loud, not skipped);
* this demo implements 17 of the 23 registered types. Not implemented: ``strip_cjk_inner_spaces``,
  ``strip_trailing_cjk_note``, ``confusable_date_normalize``, ``policy_backdating``, ``hk_id_normalize``,
  ``fna_objectives`` (some are product-line specific or depend on today's date).

This is a re-implementation for teaching, not the production code. ``check_parity.py`` compares it
with the real engine when you point it at a service checkout.
"""

from __future__ import annotations

import re
import unicodedata
from typing import Any, Callable, Mapping, Sequence

Rule = Mapping[str, Any]
Fields = dict[str, Any]


def _targets(fields: Mapping[str, Any], rule: Rule) -> list[str]:
    names = rule.get("fields")
    if names is None:
        return list(fields.keys())
    return [n for n in names if n in fields]


def _params(rule: Rule) -> Mapping[str, Any]:
    return rule.get("params") or {}


def _strip_whitespace(fields: Fields, rule: Rule) -> Fields:
    out = dict(fields)
    for k in _targets(fields, rule):
        if isinstance(out[k], str):
            out[k] = out[k].strip()
    return out


def _normalize_whitespace(fields: Fields, rule: Rule) -> Fields:
    """Coerce to str, turn U+3000 and any whitespace run into one ASCII space, strip."""
    out = dict(fields)
    for k in _targets(fields, rule):
        v = out[k]
        if v is None:
            continue
        out[k] = re.sub(r"\s+", " ", str(v).replace("\u3000", " ")).strip()
    return out


def _char_map(fields: Fields, rule: Rule) -> Fields:
    mapping: Mapping[str, str] = _params(rule).get("map", {})
    if not mapping:
        return dict(fields)
    pattern = re.compile("[" + re.escape("".join(mapping)) + "]")
    out = dict(fields)
    for k in _targets(fields, rule):
        v = out[k]
        if isinstance(v, str) and v:
            out[k] = pattern.sub(lambda m: mapping[m.group()], v)
    return out


def _ideographic_spacing(fields: Fields, rule: Rule) -> Fields:
    """Join ASCII-space-separated tokens with U+3000; a single token is left unchanged."""
    out = dict(fields)
    for k in _targets(fields, rule):
        v = out[k]
        if isinstance(v, str) and v:
            parts = [p for p in v.split(" ") if p != ""]
            out[k] = "\u3000".join(parts) if len(parts) > 1 else v
    return out


def _value_map(fields: Fields, rule: Rule) -> Fields:
    mapping = _params(rule).get("map", {})
    case_insensitive = _params(rule).get("case_insensitive", True)
    out = dict(fields)
    for k in _targets(fields, rule):
        v = out[k]
        if not isinstance(v, str):
            continue
        stripped = v.strip()
        if stripped in mapping:
            out[k] = mapping[stripped]
        elif case_insensitive and stripped.lower() in mapping:
            out[k] = mapping[stripped.lower()]
    return out


def _slash_split_value_map(fields: Fields, rule: Rule) -> Fields:
    """Split on a separator, map each token (lower-cased lookup), rejoin. A list-normalising rule."""
    mapping = _params(rule).get("map", {})
    separator = _params(rule).get("separator", "/")
    join_with = _params(rule).get("join_with", " / ")
    out = dict(fields)
    for k in _targets(fields, rule):
        v = out[k]
        if isinstance(v, str) and v.strip():
            parts = [p.strip() for p in v.split(separator)]
            out[k] = join_with.join(mapping.get(p.lower(), p) for p in parts)
    return out


def _pin_by_pattern(fields: Fields, rule: Rule) -> Fields:
    pattern = re.compile(_params(rule)["pattern"])
    canonical = _params(rule).get("canonical")
    branches = _params(rule).get("branches", [])
    out = dict(fields)
    for k in _targets(fields, rule):
        v = out[k]
        if not (isinstance(v, str) and v and pattern.search(v)):
            continue
        matched = False
        for branch in branches:
            if branch["contains"] in v:
                out[k], matched = branch["value"], True
                break
        if not matched and canonical is not None:
            out[k] = canonical
    return out


def _null_if_in(fields: Fields, rule: Rule) -> Fields:
    values = _params(rule).get("values", [])
    ci = _params(rule).get("case_insensitive", True)
    wanted = {v.lower() for v in values} if ci else set(values)
    out = dict(fields)
    for k in _targets(fields, rule):
        v = out[k]
        if isinstance(v, str) and ((v.strip().lower() if ci else v.strip()) in wanted):
            out[k] = None
    return out


def _regex_replace(fields: Fields, rule: Rule) -> Fields:
    pattern = re.compile(_params(rule)["pattern"])
    repl = _params(rule).get("repl", "")
    out = dict(fields)
    for k in _targets(fields, rule):
        if isinstance(out[k], str):
            out[k] = pattern.sub(repl, out[k])
    return out


def _code_normalize(fields: Fields, rule: Rule) -> Fields:
    strip = re.compile(_params(rule).get("strip_chars_pattern", r"[\s-]+"))
    upper = _params(rule).get("uppercase", True)
    out = dict(fields)
    for k in _targets(fields, rule):
        v = out[k]
        if isinstance(v, str) and v:
            compact = strip.sub("", v)
            out[k] = compact.upper() if upper else compact
    return out


def _conditional_null(fields: Fields, rule: Rule) -> Fields:
    """Null the targets when another field matches (``when_values_in``) or is present / absent (``when_present``)."""
    params = _params(rule)
    when_v = fields.get(params["when_field"])
    if "when_present" in params:
        present = isinstance(when_v, str) and bool(when_v.strip())
        met = present if params["when_present"] else not present
    else:
        ci = params.get("case_insensitive", True)
        wanted = {v.lower() for v in params.get("when_values_in", [])} if ci else set(params.get("when_values_in", []))
        met = isinstance(when_v, str) and ((when_v.strip().lower() if ci else when_v.strip()) in wanted)
    if not met:
        return dict(fields)
    out = dict(fields)
    for k in _targets(fields, rule):
        out[k] = None
    return out


def _presence_to_label(fields: Fields, rule: Rule) -> Fields:
    label = _params(rule).get("true_label", "Signed")
    false_values = {v.lower() for v in _params(rule).get("false_values", ["false", "no", "n", ""])}
    out = dict(fields)
    for k in _targets(fields, rule):
        v = out[k]
        if isinstance(v, str):
            low = v.strip().lower()
            out[k] = None if low in false_values else (label if v.strip() else None)
        else:
            out[k] = None
    return out


def _unicode_normalize(fields: Fields, rule: Rule) -> Fields:
    form = _params(rule).get("form", "NFKC")
    out = dict(fields)
    for k in _targets(fields, rule):
        if isinstance(out[k], str) and out[k]:
            out[k] = unicodedata.normalize(form, out[k])
    return out


def _pad_slash_date(fields: Fields, rule: Rule) -> Fields:
    pattern = re.compile(_params(rule).get("pattern", r"(\d{4})/(\d{1,2})/(\d{1,2})"))
    out = dict(fields)
    for k in _targets(fields, rule):
        if isinstance(out[k], str) and out[k]:
            out[k] = pattern.sub(lambda m: f"{m.group(1)}-{m.group(2).zfill(2)}-{m.group(3).zfill(2)}", out[k])
    return out


def _set_constant(fields: Fields, rule: Rule) -> Fields:
    out = dict(fields)
    for k in _targets(fields, rule):
        out[k] = _params(rule).get("value")
    return out


def _default_if_empty(fields: Fields, rule: Rule) -> Fields:
    """Null or whitespace-only becomes the literal; non-empty values are left alone."""
    out = dict(fields)
    for k in _targets(fields, rule):
        cur = out[k]
        if cur is None or (isinstance(cur, str) and not cur.strip()):
            out[k] = _params(rule).get("value")
    return out


def _parse_era_date(raw: str, base_years: Mapping[str, int]) -> str | None:
    """Verbatim era date text to ISO, or None when it does not parse (same steps as the service)."""
    if not raw:
        return None
    text = unicodedata.normalize("NFKC", raw).replace(" ", "").replace("\u3000", "")
    alt = "|".join(sorted((re.escape(k) for k in base_years), key=len, reverse=True))
    era_re = re.compile(rf"(?:{alt})\s*(\u5143|\d{{1,2}})\s*\u5e74\s*(\d{{1,2}})\s*\u6708\s*(\d{{1,2}})\s*\u65e5")
    marker_re = re.compile(rf"({alt})")
    plain_re = re.compile(r"(\d{4})\s*\u5e74\s*(\d{1,2})\s*\u6708\s*(\d{1,2})\s*\u65e5")
    m = era_re.search(text)
    if m:
        marker = marker_re.search(text[: m.start() + 4])
        key = marker.group(1) if marker else None
        if key not in base_years:
            return None
        num, month_s, day_s = m.groups()
        n = 1 if num == "\u5143" else int(num)
        year, month, day = int(base_years[key]) + n, int(month_s), int(day_s)
    else:
        p = plain_re.search(text)
        if not p:
            return None
        year, month, day = (int(g) for g in p.groups())
    if not (1 <= month <= 12 and 1 <= day <= 31):  # day is checked against 1..31 only, like the service
        return None
    return f"{year:04d}-{month:02d}-{day:02d}"


def _era_date_convert(fields: Fields, rule: Rule) -> Fields:
    """Convert a verbatim era date to ISO into the target field (only if it parses), then drop the raw field."""
    params = _params(rule)
    base_years = params.get("era_base_years", {})
    drop = params.get("drop_source_fields", True)
    out = dict(fields)
    for mapping in params.get("mappings", []):
        raw_field, target = mapping["raw_field"], mapping["target_field"]
        raw = out.get(raw_field)
        if isinstance(raw, str) and raw:
            parsed = _parse_era_date(raw, base_years)
            if parsed:
                out[target] = parsed
        if drop:
            out.pop(raw_field, None)
    return out


RULE_HANDLERS: dict[str, Callable[[Fields, Rule], Fields]] = {
    "strip_whitespace": _strip_whitespace,
    "normalize_whitespace": _normalize_whitespace,
    "char_map": _char_map,
    "ideographic_spacing": _ideographic_spacing,
    "value_map": _value_map,
    "slash_split_value_map": _slash_split_value_map,
    "pin_by_pattern": _pin_by_pattern,
    "null_if_in": _null_if_in,
    "regex_replace": _regex_replace,
    "code_normalize": _code_normalize,
    "conditional_null": _conditional_null,
    "presence_to_label": _presence_to_label,
    "unicode_normalize": _unicode_normalize,
    "pad_slash_date": _pad_slash_date,
    "set_constant": _set_constant,
    "default_if_empty": _default_if_empty,
    "era_date_convert": _era_date_convert,
}
RULE_TYPES = tuple(RULE_HANDLERS)


def run_rules(fields: Mapping[str, Any], rules: Sequence[Rule]) -> Fields:
    """Apply the ordered rule list; raise ``ValueError`` on an unknown type. The input is not changed."""
    result: Fields = dict(fields)
    for rule in rules:
        handler = RULE_HANDLERS.get(rule["type"])
        if handler is None:
            raise ValueError(f"Unsupported postprocess rule type '{rule['type']}'")
        result = handler(result, rule)
    return result
