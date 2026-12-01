"""Fake environment store (SIMULATION).

Two tables, as in the real service: a profile table and a feature-config table.
Semantics copied from what the real init scripts do:
- put = upsert of the WHOLE item (no merge, no condition, no history);
- the class has no delete method (the real scripts have none either);
- items built by the init-script helpers carry the same constant version text.

`raw_delete_via_cli` stands for the raw cloud command line that the lessons file mentions for
old keys. It is deliberately outside the Store class: no demo tool calls it except the explicit
manual step `rollback.py --delete-leftovers`.
"""

from __future__ import annotations

import copy
from pathlib import Path
from typing import Any

from common import DemoError, ENVS, TABLES, VERSION_STAMP, canonical_json, item_key, read_json, write_json


def make_profile_item(profile_id: str, payload: dict[str, Any]) -> dict[str, Any]:
    """Item shape written by the profile init script: enabled always true, version always '1.0'."""
    return {
        "config_type": "bundled_profile",
        "config_key": profile_id,
        "profile_id": profile_id,
        "enabled": True,
        "version": VERSION_STAMP,
        "payload": copy.deepcopy(payload),
    }


def make_feature_item(country: str, doc_type: str, channel: str, feature_id: str,
                      config: dict[str, Any]) -> dict[str, Any]:
    """Item shape written by the feature-config init script (pk = country#docType, sk = channel#featureId)."""
    return {
        "pk": f"{country}#{doc_type}",
        "sk": f"{channel}#{feature_id}",
        "country": country,
        "channel": channel,
        "doc_type": doc_type,
        "feature_id": feature_id,
        "config": copy.deepcopy(config),
        "enabled": True,
        "version": VERSION_STAMP,
    }


class Store:
    """One environment: two tables keyed by item_key, plus the code features the deployed code supports."""

    def __init__(self, env: str, data: dict[str, Any] | None = None):
        if env not in ENVS:
            raise DemoError(f"unknown environment '{env}' (expected one of {', '.join(ENVS)})")
        self.env = env
        self.data = data or {"env": env, "code_features": ["base"], "profiles": {}, "features": {}}

    @staticmethod
    def path(work: Path, env: str) -> Path:
        return work / "stores" / f"{env}_store.json"

    @classmethod
    def load(cls, work: Path, env: str) -> "Store":
        if env not in ENVS:
            raise DemoError(f"unknown environment '{env}' (expected one of {', '.join(ENVS)})")
        return cls(env, read_json(cls.path(work, env)))

    def save(self, work: Path) -> None:
        write_json(self.path(work, self.env), self.data)

    @property
    def code_features(self) -> list[str]:
        return self.data["code_features"]

    def put(self, table: str, item: dict[str, Any]) -> str:
        """Upsert the whole item. Returns 'created' or 'replaced'. Nothing is kept of the old item."""
        if table not in TABLES:
            raise DemoError(f"unknown table '{table}'")
        key = item_key(item)
        outcome = "replaced" if key in self.data[table] else "created"
        self.data[table][key] = copy.deepcopy(item)
        return outcome

    def get(self, table: str, key: str) -> dict[str, Any] | None:
        item = self.data[table].get(key)
        return copy.deepcopy(item) if item is not None else None

    def keys(self, table: str) -> list[str]:
        return sorted(self.data[table])

    def scan(self, table: str, filters: list[str] | None = None) -> list[dict[str, Any]]:
        """All items (sorted by key); with filters, only items whose JSON contains one of them."""
        items = [copy.deepcopy(self.data[table][k]) for k in sorted(self.data[table])]
        if not filters:
            return items
        return [i for i in items if any(f in canonical_json(i) for f in filters)]

    def count(self, table: str) -> int:
        return len(self.data[table])


def raw_delete_via_cli(store: Store, table: str, key: str) -> bool:
    """Stands for the raw cloud CLI. The real init scripts have no delete."""
    return store.data[table].pop(key, None) is not None


def store_path_exists(work: Path, env: str) -> bool:
    return Store.path(work, env).is_file()
