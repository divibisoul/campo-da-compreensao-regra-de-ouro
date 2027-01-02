"""Finite relational audit. Internal coordinates do not renumber the Matrix 27."""
from .cc2_ro2_gate import ROOT, CYCLES, LAYERS
from .matrix_27 import load_27_position_matrix
from .matrix_cycles import _digest, load_cycle_foundations
from .matrix_initial_pilot import _need

AXES = (("B","V","S"), ("Sr","L","Sk"))
PAIRS = tuple(zip(*AXES))
LABELS = tuple("/".join(pair) for pair in PAIRS)
PHASES = ("abertura_BS","sustentacao_VL","transmutacao_SS")
NAMES = [["BRAHMA","SARASWATI"],["VISHNU","LAKSHMI"],["SHIVA","SHAKTI"]]


def topology():
    """All poles operate on their own axis. Every pair audits all pairs in order."""
    graph = {}
    for axis in AXES:
        for pole in axis:
            previous = ()
            for face in axis:
                node = face + "-em-" + pole
                graph[node] = previous
                previous = (node,)
    for origin, label in zip(PAIRS,LABELS):
        previous = ()
        for target, stage in zip(PAIRS,LABELS):
            node = label + "@" + stage
            deps = [axis[-1]+"-em-"+pole for pair in (origin,target)
                    for axis,pole in zip(AXES,pair)]
            graph[node] = tuple(dict.fromkeys(previous+tuple(deps)))
            previous = (node,)
    return graph


def audit(available, *, scope):
    """Read-only coverage at any scale. Recompute from zero after invalidation."""
    graph = topology()
    _need(type(scope) is str and 0 < len(scope.strip()) <= 128,"M3_SCOPE")
    _need(type(available) in (set,frozenset) and available <= graph.keys(),"M3_UNKNOWN")
    active = set()
    cost = [len(graph)]
    # Synchronous rounds. Each productive pass strictly reduces the residual.
    for _ in range(len(graph)+1):
        wave = {v for v in available-active if active.issuperset(graph[v])}
        if not wave:
            break
        active.update(wave)
        cost.append(len(graph)-len(active))
    a,b = (sum(v in active for v in block) for block in
           (list(graph)[:18],list(graph)[18:]))
    complete = len(active)==27
    return {"scope":scope,"internal":[a,18],"transitions":[b,9],
            "gamma":[min(a,2*b),18],"cost":cost,
            "missing":sorted(graph.keys()-available),
            "blocked":sorted(available-active),
            "resume_at":None if complete else "B/Sr",
            "state":"CONVERGED_LOCAL" if complete else "PAUSED_CONFLICT"}


def materialize(entry, records):
    """Only called after CC², RO², verified signed review and the repair challenge."""
    _need(entry["dual_par"] == list(ROOT), "M3_OPPOSITE")
    _need([v["members"] for v in load_27_position_matrix()["dual_nuclei"]] == NAMES,
          "M3_AXIS_DRIFT")
    cycles = load_cycle_foundations()["cycles"]
    _need(_digest(cycles)==CYCLES, "M3_SOURCE_DRIFT")
    lineage = entry["degrau_jaco_e_retorno"]["descent"]
    _need(len(lineage)==3, "M3_ANCESTRY")
    ancestors = []
    prior = None
    for link in reversed(lineage):
        row = records[link["fruit_id"]]
        _need(row["prior_fruit_id"]==prior and row["record_sha256"]==link["record_sha256"]
              and row["instance_id"]==ROOT[0] and row["cycle_id"]==link["cycle_id"],
              "M3_CHAIN")
        if prior is not None:
            _need(records[prior]["next_cycle_id"]==row["cycle_id"],"M3_SUCCESSION")
        prior = link["fruit_id"]
        ancestors.append(row)
    _need(row["next_cycle_id"]==entry["cycle"] and bool(entry["promovido_a_fundamento"]),
          "M3_L1")
    phases = entry["relacao_triuna"]
    # Each of the nine source observations binds the two local perspectives.
    internal = {}
    for i, pair in enumerate(PAIRS):
        stage = phases[PHASES[i]]
        refs = [r["id"] for field in LAYERS for r in cycles[i][field]]
        _need(stage["layers"]==refs and stage["hash"]==row["phases"][i]["evidence_sha256"]
              and stage["fact"]==row["phases"][i]["evidence_fact_id"], "M3_PHASE")
        for j, ancestor in enumerate(ancestors):
            proof = ancestor["phases"][i]
            _need(proof["outcome"]=="OBSERVED" and proof["phase"]==stage["phase"]
                  and ancestor["phase_bindings"][i]["fplr_refs"]==refs, "M3_LAYERS")
            for axis,pole,foundation in zip(AXES,pair,refs[:2],strict=True):
                internal[axis[j]+"-em-"+pole] = {
                    "foundation":foundation, "observation":proof["evidence_sha256"],
                    "source_step":j+1, "phase":PHASES[i]}
    graph = topology()
    seals = {}
    for node,parents in graph.items():
        seals[node] = _digest([node,internal.get(node),[seals[p] for p in parents],
                               entry["hash_factual"],entry["review_id"]])
    transitions = {k:v for k,v in seals.items() if "@" in k}
    coverage = audit(set(internal)|set(transitions),scope=entry["scope"])
    _need(coverage["state"]=="CONVERGED_LOCAL","M3_INCOMPLETE")
    return {"matriz_1":internal,"matriz_2":transitions,"matriz_3":{
        "axes":[list(axis) for axis in AXES], "order":list(LABELS),
        "coverage":coverage, "seal":_digest([seals,entry]),
        "technical_pair":list(ROOT), "field":"3(6) x 1(2)",
        "native_execution":False,"physical_analogy_only":True},
        "registro_sandhi":{
            "1_dual_par":entry["dual_par"], "2_estagio_predominante":"B/Sr",
            "3_fruto_dual":{"preventivo":_digest(entry["preventivo"]),
                            "generativo":_digest(entry["generativo"])},
            "4_relacao_parceiro":{"request":entry["review_id"],"return":entry["hash_factual"]},
            "5_infinito_finito":{"cycle":entry["cycle"],"max_rounds":28},
            "6_profundidade_relacao_gamma":coverage["gamma"],
            "7_relacao_triuna_interna":[phases[k]["hash"] for k in PHASES],
            "8_promocao_fundamento_L1":entry["promovido_a_fundamento"],
            "9_escada_jaco_360":[r["record_sha256"] for r in lineage]}}


def review_growth(available, *, scope, events, base):
    """Join structural coverage with an independent, non-promoting attribute journal.

    A paused local audit may keep findings. Topological closure never certifies them.
    """
    from .sandhi_growth import catalogue_inputs, review
    coverage = audit(available, scope=scope)
    groups, sources, gaps = catalogue_inputs()
    growth = review(groups, sources, events, anchor=base)
    return {"coverage": coverage, "growth": growth, "source_gaps": gaps,
            "pending_nodes": coverage["missing"] + coverage["blocked"],
            "scope": "REVIEW_ONLY", "canonical_promotion": False}
