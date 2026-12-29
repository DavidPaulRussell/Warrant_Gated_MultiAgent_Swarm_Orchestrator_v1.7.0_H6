# B08 — Rollback Register

| ID | Mechanism | Evidence | Result |
|---|---|---|---|
| RB-B08-01 | Evidence regeneration rollback: deleting generated evidence and rerunning `src/run_*.py` reproduces baseline digest (timing-stripped) | `validation/replay_baseline.json`, `validation/replay.json` | 3 cold replays identical |
| RB-B08-02 | Probe-level rollback/restore checks (where applicable in probe): Swarm router disjoint keys, topology validation, atomic records, deadlock and Byzantine checks. | `qualification/b08_core.json` | Recorded in metrics |
| RB-B08-03 | Production rollback | Not applicable: no production deployment; PRODUCTION HOLD remains | OPEN |

No source vault, deliverable package, or external system is modified by this execution; all writes are confined to `execution/B08_Warrant_Gated_MultiAgent_Swarm_Orchestrator/`.
