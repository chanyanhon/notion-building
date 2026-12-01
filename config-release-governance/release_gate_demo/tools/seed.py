"""Synthetic world for the demo (SIMULATION): one repository, three environment stores.

Tickets (letters only):
  TKT-Z  baseline config (on every branch)
  TKT-A  changes the hints of form_a (already on uat)
  TKT-B  adds a NEW form, form_c: one profile and two feature configs (new items)
  TKT-C  changes form_b and needs the code feature 'validator_hints_v2' (config before code fails)
Branches: main (production), uat, develop. uat is an ancestor of develop in the default world.
Stores: dev follows develop, uat follows uat, prod follows main. Two drifts are built in, as
real environments have them: a hand edit in dev (form_b extraction) and a hand edit in prod
(a feature config of the other country, c2#form_x) that git does not know.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from common import ENV_BRANCH, ENVS, work_dir
from gitsim import Repo
from store import Store, make_feature_item, make_profile_item

NEW_CODE = "validator_hints_v2"


def profile_file(profile_id: str) -> str:
    return f"bundled_profiles/{profile_id}.json"


def feature_file(country: str, doc: str, channel: str, feature: str) -> str:
    return f"feature_configs/{country}#{doc}/{channel}#{feature}.json"


def profile_payload(dpi: int, max_pages: Any, hints: str, needs_code: str | None = None) -> dict[str, Any]:
    payload: dict[str, Any] = {"dpi": dpi, "max_pages": max_pages, "hints": hints}
    if needs_code:
        payload["needs_code"] = needs_code
    return payload


def extraction_config(timeout_s: Any = 60) -> dict[str, Any]:
    return {"model": "model-x", "temperature": 0.0, "timeout_s": timeout_s}


def validation_config(timeout_s: Any = 60) -> dict[str, Any]:
    return {"model": "model-y", "temperature": 0.0, "timeout_s": timeout_s}


def form_files(country: str, doc: str, profile_id: str, payload: dict[str, Any]) -> dict[str, Any]:
    """The profile file plus the two feature-config files of one form."""
    return {
        profile_file(profile_id): payload,
        feature_file(country, doc, "*", "extraction"): extraction_config(),
        feature_file(country, doc, "*", "validation"): validation_config(),
    }


def base_repo() -> Repo:
    repo = Repo()
    repo.branches["develop"] = []
    files: dict[str, Any] = {}
    files.update(form_files("c1", "form_a", "form_a.profile_v1", profile_payload(200, 3, "hint set 1")))
    files.update(form_files("c1", "form_b", "form_b.profile_v1", profile_payload(200, 2, "hint set 1")))
    files.update(form_files("c2", "form_x", "form_x.profile_v1", profile_payload(150, 1, "hint set 1")))
    repo.commit("develop", "TKT-Z: baseline config", files)
    repo.new_branch("main", "develop")
    repo.commit("develop", "TKT-A: tune hints of form_a",
                {profile_file("form_a.profile_v1"): profile_payload(200, 3, "hint set 2")})
    repo.new_branch("uat", "develop")
    repo.commit("develop", "TKT-B: add form_c (new profile and feature configs)",
                form_files("c1", "form_c", "form_c.profile_v1", profile_payload(300, 4, "hint set 1")))
    repo.commit("develop", "TKT-C: form_b hints, needs validator_hints_v2",
                {profile_file("form_b.profile_v1"): profile_payload(200, 2, "hint set 3", NEW_CODE)})
    repo.checkout("develop")
    return repo


def store_from_tree(env: str, tree: dict[str, Any], code_features: list[str]) -> Store:
    """Fill a store from a tree the way the two init scripts would (whole items, constant version)."""
    store = Store(env)
    store.data["code_features"] = list(code_features)
    for path, content in sorted(tree.items()):
        parts = path.split("/")
        if parts[0] == "bundled_profiles":
            store.put("profiles", make_profile_item(parts[1][:-5], content))
        elif parts[0] == "feature_configs":
            country, doc = parts[1].split("#", 1)
            channel, feature = parts[2][:-5].split("#", 1)
            store.put("features", make_feature_item(country, doc, channel, feature, content))
    return store


def build_world(work: Path) -> tuple[Repo, dict[str, Store]]:
    """Create repo.json and the three stores in *work* (replacing what was there)."""
    repo = base_repo()
    stores = {
        "dev": store_from_tree("dev", repo.tree("develop"), ["base", NEW_CODE]),
        "uat": store_from_tree("uat", repo.tree("uat"), ["base"]),
        "prod": store_from_tree("prod", repo.tree("main"), ["base"]),
    }
    # Drift that git does not know about (hand edits).
    stores["dev"].data["features"]["c1#form_b|*#extraction"]["config"]["timeout_s"] = 90
    stores["prod"].data["features"]["c2#form_x|*#extraction"]["config"]["timeout_s"] = 75
    repo.save(work / "repo.json")
    for env in ENVS:
        stores[env].save(work)
    return repo, stores


def load_world(work: Path) -> tuple[Repo, dict[str, Store]]:
    return Repo.load(work / "repo.json"), {env: Store.load(work, env) for env in ENVS}


# --- promotion scenarios (histories only) ---------------------------------------------------

SCENARIO_TICKETS = {
    "safe": "TKT-B,TKT-C",
    "review": "TKT-B,TKT-C",
    "nothing": "",
    "blocked_rebased_copy": "TKT-A,TKT-B,TKT-C",
    "blocked_uat_only": "TKT-B,TKT-C",
    "merged_no_ff": "TKT-B,TKT-C",
    "after_back_merge": "",
}

SCENARIO_NOTES = {
    "safe": "uat is an ancestor of develop; both new commits belong to the expected tickets.",
    "review": "Fast-forward is possible, but one commit of an unlisted ticket (TKT-E) comes along.",
    "nothing": "uat already holds everything on develop.",
    "blocked_rebased_copy": "uat holds a rebased COPY of TKT-A (same subject and content, new hash): to the check it is a commit only on uat.",
    "blocked_uat_only": "uat holds a commit that exists nowhere else (work of another team).",
    "merged_no_ff": "develop was merged into uat WITH a merge commit: uat now has a commit develop lacks.",
    "after_back_merge": "the same history after uat was merged back into develop: the heads are equal.",
}


def scenario_repo(name: str) -> Repo:
    repo = base_repo()
    if name == "safe":
        pass
    elif name == "review":
        repo.commit("develop", "TKT-E: unrelated tweak to form_a",
                    {profile_file("form_a.profile_v1"): profile_payload(220, 3, "hint set 2")})
    elif name == "nothing":
        repo.fast_forward("uat", "develop")
    elif name == "blocked_rebased_copy":
        repo.branches["uat"] = repo.branches["uat"][:1]
        a_id = repo.branches["develop"][1]
        repo.rebased_copy(a_id, "uat")
    elif name == "blocked_uat_only":
        repo.commit("uat", "TKT-H: change made by another team on uat only",
                    {feature_file("c2", "form_x", "*", "extraction"): extraction_config(45)})
    elif name == "merged_no_ff":
        repo.merge("uat", "develop", no_ff=True)
    elif name == "after_back_merge":
        repo.merge("uat", "develop", no_ff=True)
        repo.merge("develop", "uat")
    else:
        raise KeyError(name)
    return repo
