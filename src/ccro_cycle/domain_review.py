"""Situated bilateral review. Similar functions never confer transfer rights."""
from copy import deepcopy
from importlib.resources import files
import json

from .matrix_cycles import _digest
from .sandhi_growth import _require, _text, seed

DIMENSIONS = ("nature", "realm", "place", "time", "scale", "kind", "degree")
PROFILE = {"owner", *DIMENSIONS, "fplr", "mechanism", "source"}


def registry_rules():
    raw = files("ccro_cycle.data").joinpath("relational-core.v1.json").read_text(encoding="utf8")
    data = json.loads(raw)["domain_registry"]
    keys = {k: {x["id"] for x in data[k]} for k in
            ("foundations", "principles", "laws", "mechanisms")}
    rules = {}
    for r in data["situated_rules"]:
        _require(r["id"] not in rules and r["foundation_ref"] in keys["foundations"]
                 and r["principle_ref"] in keys["principles"]
                 and r["law_refs"] and set(r["law_refs"]) <= keys["laws"]
                 and r["mechanism_refs"] and set(r["mechanism_refs"]) <= keys["mechanisms"],
                 "DOMAIN_REGISTRY_LINK")
        rules[r["id"]] = r
    return rules


def bind(pair, profiles, owner_classes):
    """Bind A2 to two independently described contexts. A source is a locator, not proof."""
    _require(type(profiles) is list and len(profiles) == 2 and type(pair) is list
             and len(pair) == 2 and all(_text(x) for x in pair)
             and pair[0].casefold() != pair[1].casefold(), "DOMAIN_PAIR")
    rules = registry_rules()
    for owner, profile in zip(pair, profiles, strict=True):
        _require(type(profile) is dict and set(profile) == PROFILE
                 and profile["owner"] == owner
                 and all(_text(profile[k]) for k in PROFILE - {"fplr"}), "DOMAIN_PROFILE")
        refs = profile["fplr"]
        seed(owner, refs)
        if refs["R"] in rules:
            rule = rules[refs["R"]]
            _require(profile["realm"] == rule["scope"]
                     and refs["F"] == rule["foundation_ref"]
                     and refs["P"] == rule["principle_ref"]
                     and refs["L"] in rule["law_refs"]
                     and profile["mechanism"] in rule["mechanism_refs"], "DOMAIN_RULE_SCOPE")
    left, right = profiles
    _require(owner_classes == left["fplr"], "DOMAIN_OWNER_CLASSES")
    different = [k for k in DIMENSIONS if left[k] != right[k]]
    return {"profiles":deepcopy(profiles), "different":different,
            "comparison":"ANALOGY_ONLY" if different else "SAME_CONTEXT_REVIEW",
            "questions":[{"from":a,"to":b,"state":"REQUIRES_TARGET_EVIDENCE"}
                         for a,b in (pair, pair[::-1])],
            "known_rules":[p["fplr"]["R"] in rules for p in profiles],
            "context_digest":_digest(profiles), "transfer_authorized":False}
