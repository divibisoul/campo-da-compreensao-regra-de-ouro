import copy
from pathlib import Path
import shutil
import pytest
from ccro_cycle.pole_source_projection import project_pole_sources,verify_pole_sources,read_profile_assertion, SOURCE_FILES

ROOT=Path(__file__).resolve().parents[1]

def test_six_existing_profiles_and_twenty_four_open_slots():
    p=project_pole_sources(ROOT)
    assert [r['identity_ref'] for r in p['profiles']]==['BRAHMA','SARASWATI','VISHNU','LAKSHMI','SHIVA','SHAKTI']
    assert len(p['slots'])==24 and len({(s['identity_ref'],s['kind']) for s in p['slots']})==24
    assert all(s['state']=='LACUNA' and s['individual_fplr_ref'] is None for s in p['slots'])
    assert p['coverage']=={'historical_profiles_source_bound':6,'individual_fplr_slots':24,'individual_fplr_source_bound':0,'role_context_crosswalks':6,'missing_individual_source':24}
    assert not p['canonical_promotion'] and not p['semantic_truth_verified'] and not p['runtime_activation']
    assert all(s['role_context'] is None for s in p['slots'] if s['kind']!='F')
    assert [s['role_context']['ref'] for s in p['slots'] if s['kind']=='F']==['F1.E','F1.M','F2.E','F2.M','F3.E','F3.M']
    assert verify_pole_sources(ROOT,p)==p

def test_profile_resolves_original_without_duplicate_catalogue():
    p=project_pole_sources(ROOT)
    for r in p['profiles']:
        raw=read_profile_assertion(ROOT,p,r['identity_ref'])
        assert raw['id']==r['historical_profile_id']
    assert read_profile_assertion(ROOT,p,'SHAKTI')['tradition_scope'].startswith('Trika')
    assert read_profile_assertion(ROOT,p,'SARASWATI')['model_role']=='Knowledge, speech and structuring.'
    assert read_profile_assertion(ROOT,p,'LAKSHMI')['status'].endswith('RESTORED_FROM_PARALLEL_ONLY_RECORD')
    assert p['conflicts']['parvati']['state']=='OPEN_FOR_SOURCE_RECONCILIATION'

@pytest.mark.parametrize('identity',['Parvati','KALI','SHIVA-ULTIMATE-REALITY','brahma','CCRO','N02'])
def test_no_alias_or_owner_replacement(identity):
    p=project_pole_sources(ROOT)
    with pytest.raises(ValueError):read_profile_assertion(ROOT,p,identity)

@pytest.mark.parametrize('alter',['wrong_pole','other_tradition','forged_e2','fake_promotion','binding'])
def test_projection_rejects_forgeries(alter):
    p=project_pole_sources(ROOT)
    if alter=='wrong_pole':p['profiles'][0]['historical_profile_id']=p['profiles'][1]['historical_profile_id']
    elif alter=='other_tradition':p['profiles'][4]['tradition_scope']='Every tradition'
    elif alter=='forged_e2':p['slots'][0]['owner_evidence']={'state':'REAL_LOCAL_RECORD','E2':'PASS'}
    elif alter=='fake_promotion':p['semantic_truth_verified']=True
    else:p['slots'][0]['individual_fplr_ref']='F1.E'
    with pytest.raises(ValueError):verify_pole_sources(ROOT,p)

def copy_sources(tmp):
    for source in SOURCE_FILES:
        dest=tmp/source;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/source,dest)

def test_tampered_source_missing_or_escape(tmp_path):
    copy_sources(tmp_path);p=project_pole_sources(tmp_path)
    assert verify_pole_sources(tmp_path,p)==p
    file=tmp_path/'data/shiva-shakti-trimurti-tridevi.v1.json'
    original=file.read_bytes();file.write_bytes(original+b' ')
    with pytest.raises(ValueError,match='SOURCE_HASH'):project_pole_sources(tmp_path)
    file.unlink()
    with pytest.raises(ValueError):project_pole_sources(tmp_path)
    file.symlink_to(ROOT/'data/shiva-shakti-trimurti-tridevi.v1.json')
    with pytest.raises(ValueError):project_pole_sources(tmp_path)

def test_reuse_rules_not_new_rg_and_source_reference_scope():
    p=project_pole_sources(ROOT)
    assert {r['id'] for r in p['governance_refs']} >= {'RG-147','RG-148','RG-150','RG-152'}
    assert all(r['scope']=='METHOD_GOVERNANCE_NOT_INDIVIDUAL_POLE_RULE' for r in p['governance_refs'])
    assert p['external_source_reference_catalog']['scope']=='HISTORICAL_REFERENCE_IDS_NOT_EXTERNAL_VERIFICATION'
    assert all(r['claim_to_external_source_mapping']=='NOT_INFERRED_FROM_GLOBAL_REFERENCE_LIST' for r in p['profiles'])
    assert p['conflicts']['rule_migration']['state']=='HISTORICAL_IDENTIFIER_MIGRATION_PRESERVED'
