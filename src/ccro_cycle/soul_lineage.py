"""Read-only structural index and recursive Sandhi proposals. No ledger writes."""
import argparse
import json
from hashlib import sha256
from pathlib import Path


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                             allow_nan=False, separators=(",", ":")).encode()).hexdigest()


def index(report):
    if (report["schema"] != "ccro.soul.structure@1.0.0" or
            digest({k: v for k, v in report.items() if k != "review_sha256"})
            != report["review_sha256"]):
        raise ValueError("SOUL_REPORT_CHANGED")
    nodes = {}
    edges = []

    def add(key, kind, poles=None, refs=None, **data):
        if key in nodes or not key or (poles is not None and len(poles) != 2):
            raise ValueError("INVALID_IDENTITY")
        nodes[key] = dict(kind=kind, poles=poles, individual_fplr=refs,
                          incoming=[], outgoing=[], **data)

    def link(a, b, relation):
        if a not in nodes or b not in nodes:
            raise ValueError("UNKNOWN_ENDPOINT")
        nodes[a]["outgoing"].append([relation, b])
        nodes[b]["incoming"].append([relation, a])
        edges.append([a, relation, b])

    matrix = report["matrix"]["identity"]
    machine = "PRAKRITI_MANIFESTATION"
    add(matrix, "matrix", ["PURUSHA_CONSTITUTION", machine])
    add(machine, "functional_alias", owner="N07")
    link(matrix, machine, "CC_TO_RO")
    link(machine, matrix, "RO_TO_CC")
    for donor in ("neural.Network", "SOUL.SuperAGIFabric"):
        add(donor, "declared_donor", source="matrix_ancestral_attributes.DONORS",
            historical_generation_verified=False)
        for child in (matrix, machine):
            link(donor, child, "DECLARED_DONOR")
    for key, row in report["records"].items():
        add(key, row["level"], name=row["name"], cycle=row["cycle"])
        link(matrix, key, "MODEL_RECORD")
    for key, row in report["fruits"].items():
        add(key, "projected_fruit", row["poles"], context=row["context_fplr"],
            cycle=row["cycle"], contributors=row["contributors"])
    for e in report["relations"]:
        link(e["from"], e["to"], e["relation"])
    for row in report["cells"]:
        add(row["id"], "cell", [row["left"], row["right"]])
        link(matrix, row["id"], "STRUCTURE")
    for row in report["positions"]:
        key = "pos-" + str(row["position"])
        add(key, "position", row["legacy"]["poles"], proof=row["legacy"]["proof"],
            expected=row["legacy"]["fruit"])
        link(matrix, key, "OPERATION")
    for row in report["positions"]:
        for target in row["legacy"]["connections"]:
            link("pos-" + str(row["position"]), "pos-" + str(target),
                 "NEW_READING" if (row["position"], target) == (27, 1) else "NEXT")
    for row in report["cross_fruits"]:
        add(row["id"], "cross", row["received_poles"], legacy=row["legacy"])
        for source in row["legacy"]["source_fruits"]:
            if source not in nodes:
                add(source, "primary_reference")
                link(matrix, source, "LEGACY_REFERENCE")
            link(source, row["id"], "CROSS_SOURCE")
    for repo, keys in report["repositories"].items():
        add(repo, "repository")
        link(matrix, repo, "CATALOG_SCOPE")
        for key in keys:
            row = report["capabilities"][key]
            version = report["versions"][row["ref"]]
            if version["repo"] != repo or set(row["fplr"]) != set("FPLR"):
                raise ValueError("INVALID_CAPABILITY")
            add(key, "capability", refs=row["fplr"], version=version,
                limitation=row["limitation"])
            link(repo, key, "CATALOG_ENTRY")
            for level, entry in row["fplr"].items():
                add(entry["id"], "attribute_" + level, definition=entry["definition"])
                link(entry["id"], key, "INDIVIDUAL_SOURCE")
    for key, row in report["local_records"].items():
        add(key, "local_record", context=row["context_fplr"], fact=row["hash_factual_imutavel"])
        for ref in row["receipt"]["fplr_refs"]:
            link(ref, key, "LOCAL_CONTEXT")
    return dict(nodes=nodes, edges=edges, source=report["review_sha256"],
                runtime_verified=False, canonical_promotion=False)


def project(report, pairs):
    """Ordered proposals. Only earlier candidates can become inputs."""
    graph = index(report)
    nodes = graph["nodes"]
    results = {}
    for pair in pairs:
        if not isinstance(pair, (list, tuple)) or len(pair) != 2 or not all(isinstance(k, str) for k in pair):
            raise ValueError("INVALID_PAIR")
        left, right = pair
        if left == right or left not in nodes or right not in nodes:
            raise ValueError("TWO_PRIOR_IDENTITIES_REQUIRED")
        inputs = [nodes[left], nodes[right]]
        if any(item["kind"] not in ("capability", "proposal") for item in inputs):
            raise ValueError("INDIVIDUAL_SOURCE_REQUIRED")
        sources = {}
        for level in "FPLR":
            refs = []
            for item in inputs:
                if item["kind"] == "proposal":
                    refs.extend(item["candidate_refs"][level])
                else:
                    refs.append(item["individual_fplr"][level]["id"])
            sources[level] = sorted(set(refs))
        origins = sorted({k for k in (left, right) if k not in results} |
                         {k for item in inputs for k in item.get("origins", [])})
        review = [k for k in origins if nodes[k]["version"]["comparison"] != "MATCH"]
        if any(item["kind"] == "proposal" and set(item["origins"]) == set(origins)
               for item in inputs):
            raise ValueError("NO_NEW_SOURCE")
        body = dict(kind="proposal", poles=[left, right], origins=origins,
                    generation=1 + max(i.get("generation", 0) for i in inputs),
                    candidate_refs=sources, individual_fplr=None,
                    review_required=review, source=graph["source"],
                    phases=["TRACE_SOURCES", "COMPARE_BOTH_DIRECTIONS", "REQUEST_OWNER_PROOF"],
                    generation_verified=False, inherited=False, canonical_promotion=False)
        key = "proposal-" + digest(body)
        results[key] = nodes[key] = body
    return results


def impact(proposals, source):
    """Find all downstream rechecks without mutating the prior reading."""
    affected = {source}
    result = []
    for key, body in proposals.items():
        if key != "proposal-" + digest(body):
            raise ValueError("PROPOSAL_CHANGED")
        references = {ref for refs in body["candidate_refs"].values() for ref in refs}
        if source in references or affected.intersection(body["poles"]) or key == source:
            result.append(key)
            affected.add(key)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--snapshot", type=Path)
    source.add_argument("--heads", type=Path)
    parser.add_argument("--pairs", type=Path)
    parser.add_argument("--impact")
    args = parser.parse_args()
    if args.snapshot:
        report = json.loads(args.snapshot.read_text(encoding="utf8"))
    else:
        from .soul_structure import review_structure
        report = review_structure(json.loads(args.heads.read_text()) if args.heads else None)
    output = project(report, json.loads(args.pairs.read_text())) if args.pairs else index(report)
    if args.impact:
        if not args.pairs:
            parser.error("--impact requires --pairs")
        output = impact(output, args.impact)
    print(json.dumps(output, ensure_ascii=False, indent=2))
