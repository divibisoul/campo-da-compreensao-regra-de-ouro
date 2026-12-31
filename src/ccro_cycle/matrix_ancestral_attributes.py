"""Versioned, evidence-bound attributes of both sides of the Matrix/Machine review."""
from hashlib import sha256
import json
from pathlib import Path

from .matrix_cycles import _digest, _raw, make_fact, snapshot_digest
from .matrix_initial_pilot import _canonical
from .nested_foundations import create_nested_graph
from .sandhi_fruit import record_sandhi_fruit, _read_prior
from .matrix_learning_pair_review import IDENTITY, MACHINE
from .matrix_learning_return import describe_observed_return_attributes

SCHEMA = "ccro.matrix.ancestral-attributes@1.0.0"
SOURCE_HEAD = "1cb0191d416b060494e9ffb17a807b53b2d8c88d"
# The owner names the two ancestors. These operational readings cite actual code.
# A layer's text lives only at the donor. Neither child takes free-form additions.
DONORS = (
    ("neural.Network", "Redes Neurais", "neural/parameters.go",
     "17eafb24089d292830f6bb5376562b8cef6218953e26276ad9dce071ea66f7c1", (
         ("F", 25, 35, "O estado observado inclui parâmetros e contador de aprendizagem."),
         ("P", 5, 7, "Descrever a configuração no limite da evidência disponível."),
         ("L", 12, 13, "Preservar a coerência de cada leitura sob bloqueio compartilhado."),
         ("R", 34, 34, "Ler learning_steps diretamente do contador da rede."))),
    ("SOUL.SuperAGIFabric", "Super AGI", "orchestrator/superagi_fabric.go",
     "b13205543d4dd64637414eecf0442c22632fd58ef17e79f20030bb21b44ffb12", (
         ("F", 81, 86, "A solicitação separa a etapa do agente e o cálculo opcional."),
         ("P", 128, 136, "Distinguir o que ocorreu do que ficou dispensado."),
         ("L", 128, 158, "Conservar a correlação entre solicitação e resultado."),
         ("R", 128, 136, "Sem pedido de cálculo, registrar SKIPPED e accelerator=false."))),
)


def _require(ok, reason):
    if not ok:
        raise ValueError(reason)


def _sources():
    registry = {}
    for name, title, path, sha, layers in DONORS:
        refs = {}
        for kind, start, end, definition in layers:
            item = {"donor": name, "kind": kind, "definition": definition,
                    "head": SOURCE_HEAD, "path": path, "source_sha256": sha,
                    "lines": [start, end]}
            refs[kind] = {**item, "attribute_sha256": _digest(item)}
        registry[name] = {"identity": title, "fplr": refs,
                          "ancestry": "OWNER_DECLARED", "historical_genesis_verified": False}
    return registry


def verify_donor_files(n07_root):
    """Compare only the two source documents. A match does not attest the whole tree."""
    for _, _, path, expected, _ in DONORS:
        content = (Path(n07_root) / path).read_bytes()
        _require(sha256(content).hexdigest() == expected, "ANCESTOR_SOURCE_DRIFT")
    return _digest(_sources())


def register_operational_sources(n07_root):
    """Record source readings through the existing Sandhi mechanism, independently of children."""
    sources = _sources()
    _require(verify_donor_files(n07_root) == _digest(sources), "ANCESTOR_SOURCE_DRIFT")
    anchor = make_fact("operational-source:" + SOURCE_HEAD, _canonical(sources), SCHEMA)
    state = {"facts": [anchor], "interpretations": [], "links": [],
             "cursor": {"position": 1, "step_id": "operational-source", "offset": 0}}
    proofs = {}
    for identity, donor in sources.items():
        rows = donor["fplr"]
        content = (Path(n07_root) / rows["F"]["path"]).read_bytes()
        _require(sha256(content).hexdigest() == rows["F"]["source_sha256"], "ANCESTOR_SOURCE_DRIFT")
        lines = content.splitlines(keepends=True)
        cycle = _digest([SCHEMA, identity, donor])
        excerpts = {}
        for kind, row in rows.items():
            start, end = row["lines"]
            _require(1 <= start <= end <= len(lines), "ANCESTOR_NO_EVIDENCE")
            raw = b"".join(lines[start-1:end])
            excerpts[kind] = {"attribute_sha256": row["attribute_sha256"],
                              "source_range_sha256": sha256(raw).hexdigest()}
        _require(set(excerpts) == set("FPLR"), "ANCESTOR_INCOMPLETE")
        observations = [
            ("BEGINNING", {"identity": identity, "source_sha256": sha256(content).hexdigest()}),
            ("MIDDLE", {"typed_excerpts": excerpts}),
            ("END", {"reconstructed_sha256": sha256(b"".join(lines)).hexdigest(),
                     "verified_layers": list(excerpts)}),
        ]
        phases, previous = [], None
        for phase, observation in observations:
            fact = make_fact("donor:" + cycle + ":" + phase, _canonical(observation), SCHEMA)
            state["facts"].append(fact)
            phases.append({"phase": phase, "evidence_fact_id": fact["id"],
                           "evidence_sha256": fact["sha256"], "outcome": "OBSERVED",
                           "previous_evidence_fact_id": previous})
            previous = fact["id"]
        poles = (("CONFIGURATION", "MEASURED_STEPS") if identity == "neural.Network"
                 else ("REQUEST_CORRELATION", "STAGE_RESULT"))
        result = record_sandhi_fruit(
            create_nested_graph(identity, "meso", "CCRO"), state, instance_id=identity,
            cycle_id=cycle, next_cycle_id=_digest([cycle, "NEXT"]), prior_fruit_id=None,
            fruit_poles=dict(zip(("structuring", "manifesting"), poles)), phases=phases)
        _require(result["appended"], "ANCESTOR_MISSING_FRUIT")
        state = result["state"]
        receipt = result["receipt"]
        proofs[identity] = {"fruit_id": receipt["fruit_id"], "record_sha256": receipt["record_sha256"]}
    known = _read_prior(json.loads(_canonical(state)))
    for name, proof in proofs.items():
        saved = known[proof["fruit_id"]]
        _require(saved["instance_id"] == name and saved["record_sha256"] == proof["record_sha256"],
                 "ANCESTOR_NOT_REOPENED")
    return {"state": state, "proofs": proofs, "snapshot_sha256": snapshot_digest(state),
            "scope": "LOCAL_SOURCE_READING_ONLY"}


def inherit_pair_attributes(state, *, n07_root, **verification):
    """Reopen signed state first. No caller-supplied parent, child, or definition."""
    registration = register_operational_sources(n07_root)
    source_digest = _digest(_sources())
    prior = describe_observed_return_attributes(state, **verification)
    receipt = json.loads(_raw(state["facts"][-2]))["matrix_context_review"]
    matrix, machine, pair = prior["observed_attributes"]
    _require([matrix["subject"], machine["subject"]] == [IDENTITY, MACHINE],
             "ANCESTOR_TARGET_IDENTITY")
    _require(machine["learning_steps_before"] == machine["learning_steps_after"]
             and machine["machine_before_sha256"] == machine["machine_after_sha256"],
             "ANCESTOR_OBSERVATION_CHANGED")
    _require(receipt["context"]["pair_ref"] == pair["subject"]
             and pair["receipt_sha256"] == receipt["receipt_sha256"]
             and receipt["native_effect"] == "NOT_EXECUTED", "ANCESTOR_REVIEW_SCOPE")
    sources = _sources()
    children = []
    for index, (target, predecessor) in enumerate(zip((matrix, machine), prior["attribute_predecessors"], strict=True)):
        _require(predecessor["identity"] == target["subject"], "ANCESTOR_PRIOR_IDENTITY")
        inherited = []
        for donor, info in sources.items():
            inherited.append({"from": donor, "to": target["subject"],
                              **registration["proofs"][donor],
                              "fplr_refs": {k: v["attribute_sha256"] for k, v in info["fplr"].items()},
                              "dimension": target["observed_stage_scope"],
                              "observation_sha256": _digest(target)})
        children.append({"identity": target["subject"], "predecessor": predecessor,
                         "existing_context": target["fplr_by_side"][index],
                         "inherited": inherited})
    body = {"schema": SCHEMA, "donors": sources, "donors_sha256": source_digest,
            "source_registration": registration,
            "subjects": children, "prior_projection_sha256": prior["projection_sha256"],
            "source_record": prior["source_record_id"],
            "source_record_sha256": prior["source_record_sha256"],
            "observed_pair": pair["subject"], "correlation_id": receipt["correlation_id"],
            "neural_steps": [machine["learning_steps_before"], machine["learning_steps_after"]],
            "phases": prior["planned_phase_fplr_bindings"],
            "directions": prior["planned_direction_fplr_bindings"],
            "scope": "DECLARED_DONORS_VERIFIED_SOURCE_REFERENCES_ONLY",
            "unproven_genealogy": prior["genealogy"],
            "joint_native_effect": "NOT_EXECUTED", "training_authorized": False,
            "canonical_promotion": False, "herdada": False}
    return {**body, "inheritance_sha256": _digest(body)}


def verify_pair_attributes(state, candidate, **verification):
    """A self-consistent edited digest cannot substitute for the original source and receipt."""
    rebuilt = inherit_pair_attributes(state, **verification)
    _require(_digest(rebuilt) == _digest(candidate), "ANCESTOR_RECONSTRUCTION")
    return rebuilt
