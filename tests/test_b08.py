"""Pytest qualification tests for B08 (Python reference, synthetic fixtures)."""
import hashlib
import json
import os
import sys
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXEC = os.path.dirname(ROOT)
if EXEC not in sys.path:
    sys.path.insert(0, EXEC)
from _framework import core as C
from _framework import engine as E
from _framework import profiles as PR
from _framework import probes_b03_15, probes_b16_29, probes_b30_41_mega

KEY = "B08"
PROBE_NAME = "b08_core"
N_PHASES = 6


def _probe_map():
    d = {}
    for mod in (probes_b03_15, probes_b16_29, probes_b30_41_mega):
        d.update(mod.PROBES)
    return d


@pytest.fixture(scope="session")
def prof():
    return PR.make_profile(KEY)


@pytest.fixture(scope="session")
def probe(prof):
    return _probe_map()[PROBE_NAME]()


def test_01_probe_functional_ok(probe):
    assert probe["ok"] is True


def test_02_target_misses_recorded(probe):
    assert isinstance(probe["target_misses"], list)
    assert len(probe["target_misses"]) >= 1
    assert isinstance(probe["notes"], str) and probe["notes"]


def test_03_fixtures_deterministic_and_recomputed(prof):
    p = os.path.join(ROOT, "fixtures", "expected.jsonl")
    lines = [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]
    assert len(lines) == 20
    law = C.AffineLaw()
    for rec in lines:
        base = {k: v for k, v in rec.items() if k != "expected_sha256"}
        assert C.hj(base) == rec["expected_sha256"]
        out, _ = law.evaluate(rec["input"], rec["u"])
        assert list(out) == rec["expected_output"]
        assert law.sha().hex() == rec["law_sha256"]
        assert rec["build"] == KEY


def test_04_config_and_spec_hash(prof):
    cfg = json.load(open(os.path.join(ROOT, "config.json"), encoding="utf-8"))
    assert cfg["build"] == KEY
    assert cfg["production_hold"] is True
    assert cfg["spec"]["sha256"] == prof["spec_sha256"]
    assert cfg["probe"] == PROBE_NAME
    assert len(cfg["phases"]) == N_PHASES
    assert cfg["production_hold_gates"]["all_gates_green"] is False


def test_05_phase_validation_honest(prof):
    for p in prof["phases"]:
        pj = json.load(open(os.path.join(ROOT, "validation", f"phase_{p['phase']}.json"), encoding="utf-8"))
        assert pj["status"] == p["status"]
        assert pj["pass"] is (p["status"] == "PASS")
        assert isinstance(pj["reason"], str) and len(pj["reason"]) > 20
        md = os.path.join(ROOT, "validation", f"phase_{p['phase']}_report.md")
        assert os.path.isfile(md)
    last = prof["phases"][-1]
    assert last["status"] == "OPEN"


def test_06_registry_and_primary_source_flags(prof):
    src = [json.loads(l) for l in open(os.path.join(ROOT, "registry", "sources.jsonl"), encoding="utf-8")]
    assert len(src) >= 4 + len(prof["provenance"]["paired_locations"])
    spec = [s for s in src if s["id"].startswith("SRC-SPEC")][0]
    assert spec["sha256"] == prof["spec_sha256"]
    assert spec["sha_matches_spec_manifest"] is True
    locs = [s for s in src if s["id"].startswith(("SRC-PV-", "SRC-FF-"))]
    assert len(locs) == len(prof["provenance"]["paired_locations"])
    assert all("PRIMARY_SOURCE_UNVERIFIED" in s["verification"] for s in locs)
    assert all(s["used_for"].startswith("paired-location context only") for s in locs)


def test_07_replay_cold_runs_identical():
    rp = json.load(open(os.path.join(ROOT, "validation", "replay.json"), encoding="utf-8"))
    assert rp["status"] == "PASS"
    assert len(rp["runs"]) == 3
    assert all(r["match"] for r in rp["runs"])
    digests = {rp["baseline_digest"]} | {r["digest"] for r in rp["runs"]}
    assert len(digests) == 1


def test_08_dossier_and_reports_present(prof):
    for name in ("README.md", "results.md", "task-evidence.md", "decisions.md", "failure-cards.md",
                 "ff_triage.md", "mechanism-design.md", "spec-scope.md", "hardening.md",
                 "threat-model.md", "rollback-register.md", "limitations.md", "resume.md",
                 "handoff.md", "next-iteration-plan.md"):
        assert os.path.isfile(os.path.join(ROOT, name)), name
    te = open(os.path.join(ROOT, "task-evidence.md"), encoding="utf-8").read()
    assert "0 of " in te and "claimed individually satisfied" in te
    assert "PRODUCTION HOLD" in open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()


def test_09_build_receipt_and_component_run(prof):
    br = json.load(open(os.path.join(ROOT, "build-receipt.json"), encoding="utf-8"))
    assert br["build_id"] == "UMF8S-" + KEY
    assert br["digest"] == json.load(open(os.path.join(ROOT, "validation", "replay_baseline.json"), encoding="utf-8"))["digest"]
    assert br["production_hold"] is True
    cr = json.load(open(os.path.join(ROOT, "component-run.json"), encoding="utf-8"))
    assert cr["build"] == KEY


def test_10_strip_timing_and_probe_metrics(probe):
    assert E.strip_timing({"build": KEY, "elapsed_ms": 1, "p50_us": 2, "nested": {"seconds": 3, "kept": 4}}) == {"build": KEY, "nested": {"kept": 4}}
    stripped = E.strip_timing(probe)
    assert isinstance(stripped, dict) and isinstance(stripped["metrics"], dict)
    assert isinstance(probe["metrics"], dict) and len(probe["metrics"]) >= 3
