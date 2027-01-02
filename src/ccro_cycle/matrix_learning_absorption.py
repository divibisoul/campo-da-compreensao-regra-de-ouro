"""Compose existing ancestry and order gates for bounded reciprocal absorption.

Acceptance preserves input identity and scope; only observed preventive and
generative effects may support a later Sandhi. No training or promotion.
"""
from .matrix_cycles import _digest
from .matrix_learning_ancestry import PARENTS, review_prospective_inheritance
from .soul_foundational_order import describe_foundational_order,review_ordered_intent

SOURCE="Sentinel_81a29c9efb1081918dd12badc88deaa2"
KIND="ccro.soul.foundational-order.review@1.0.0"
LAYERS=("FOUNDATION","PRINCIPLE","LAW","RULE")
GOALS={"FOUNDATION":"IDENTIFY_AND_PRESERVE_ORIGIN",
       "PRINCIPLE":"AUTOIMMUNE_PREVENTIVE",
       "LAW":"AUTOEVOLUTIONARY_INVARIANT",
       "RULE":"AUTOEVOLUTIONARY_OPERATIVE"}


def prepare_foundational_absorption(original,recorded,*,target_owner="N07"):
    """Use the verified local discipline fruits, no free-form inherited attribute."""
    prior=review_prospective_inheritance(original,recorded)
    order=describe_foundational_order()
    root=order["pair_ref"];poles=[p["identity"] for p in order["first_project_unit"]["poles"]]
    intent=review_ordered_intent({"kind":"CONSTITUTIONAL_REVIEW","source":root,
                                  "target":target_owner,"poles":poles})
    # Both recipients have the same two source candidates, without turning
    # the owner that hosts a pole into the identity of that pole.
    sources=[x for x in prior["candidate_attributes"] if x["target_identity"]==poles[0]]
    if [r["source_identity"] for r in sources]!=list(PARENTS):
        raise ValueError("ABSORPTION_TWO_SOURCE_FRUITS_REQUIRED")
    fruits=[{"identity":r["source_identity"],"fruit_id":r["source_fruit_id"],
             "record_sha256":r["source_record_sha256"],
             "typed_refs":[{"kind":f["kind"],"id":f["id"],"sha256":f["sha256"]} for f in r["source_fplr"]]}
            for r in sources]
    if any([f["kind"] for f in r["typed_refs"]]!=list(LAYERS) for r in fruits):
        raise ValueError("ABSORPTION_LAYER_ORDER")
    relation_rows=[]
    for j,kind in enumerate(LAYERS):
        relation_rows.append({"layer":kind,"dual_sources":[
            {"identity":r["identity"],"fruit_id":r["fruit_id"],"ref":r["typed_refs"][j]} for r in fruits],
            "phases":["IDENTIFY_AND_ACOLHER","VERIFY_AND_ASSIMILATE","TRANSMUTE_AND_TEST"],
            "fruit_goal":GOALS[kind],"state":"SOURCE_LINKAGE_VERIFIED_TARGET_EFFECT_LACUNA"})
    plan={"source_message":SOURCE,"source_review_sha256":prior["review_sha256"],
          "relations":relation_rows,"targets":poles,"root_pair":root,
          "preventive_effect_required":True,"generative_effect_required":True,
          "new_sandhi_registered":False,"attributes_added":False,"herdada":False}
    source_context={"review_sha256":prior["review_sha256"],"source_fruits":fruits}
    data={"kind":KIND,"source":root,"target":target_owner,
          "matrix_identity":poles[0],"machine_identity":poles[1],
          "order_sha256":order["order_sha256"],"intent_receipt_sha256":_digest(intent),
          "source_context":source_context,"source_context_sha256":_digest(source_context),
          "relation_plan_sha256":_digest(plan)}
    return {"data":data,"relation_plan":plan,"data_sha256":_digest(data),
            "role_scope":"CONSTITUTIONAL_ROOT_SOURCE_AND_NATIVE_OWNER_BOUNDARY_DISTINCT",
            "training_authorized":False,"canonical_promotion":False}


def verify_foundational_absorption(original,recorded,proposal,*,target_owner="N07"):
    """Reopen the source linkage; reject changed data even with recomputed hashes."""
    expected=prepare_foundational_absorption(original,recorded,target_owner=target_owner)
    # Preserve typed JSON evidence even when Python considers 0 and False equal.
    if proposal != expected or _digest(proposal) != _digest(expected):
        raise ValueError("ABSORPTION_CONTEXT_OR_ATTRIBUTION_CHANGED")
    return expected
