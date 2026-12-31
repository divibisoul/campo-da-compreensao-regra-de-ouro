"""Local candidate gate; no production integration or canonical gate assignment."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Candidate:
    identity: str
    source_refs: tuple[str, ...]
    universes: frozenset[str]
    parent_refs: tuple[str, ...]
    reopen_trigger: str
    tests_passed: bool = False
    authorized: bool = False
    observed_fruit: str = ''
    conflict: bool = False


def assess(c: Candidate) -> tuple[str, tuple[str, ...]]:
    # Evidence is typed. Truthiness must never grant review eligibility.
    def text(value):
        return isinstance(value, str) and bool(value.strip())

    def references(values):
        return isinstance(values, tuple) and bool(values) and all(map(text, values))

    reasons = []
    if not text(c.identity) or not references(c.source_refs):
        reasons.append("provenance_missing")
    if (not isinstance(c.universes, frozenset)
            or not c.universes <= {"U1", "U2", "U3"} or len(c.universes) < 2):
        reasons.append("insufficient_universes")
    if not references(c.parent_refs):
        reasons.append("genealogy_missing")
    elif text(c.identity) and any(p.strip() == c.identity.strip() for p in c.parent_refs):
        reasons.append("self_parent")
    if not text(c.reopen_trigger):
        reasons.append("reopen_trigger_missing")
    if any(type(v) is not bool for v in (c.conflict, c.tests_passed, c.authorized)):
        reasons.append("invalid_control_type")
    if c.conflict is True:
        reasons.append("genealogy_conflict")
    if not isinstance(c.observed_fruit, str):
        reasons.append("invalid_fruit_type")
    if reasons:
        return "BLOCKED", tuple(reasons)
    if not c.tests_passed or not c.authorized or not text(c.observed_fruit):
        return "PROJECTED", ("promotion_evidence_missing",)
    return "REVIEW_ELIGIBLE", ()
