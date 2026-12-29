# B08 — Results

**Status line:** P0:PARTIAL / P1:PASS / P2:PARTIAL / P3:PASS / P4:PARTIAL / P5:OPEN
**Gate tally (G00 gate phases):** PASS=2, PARTIAL=3, BLOCKED=0, OPEN=0 (total 5; auxiliary phases are OPEN). **PRODUCTION HOLD remains.**

## Phase results
| Phase | Short title | Status | Reason (see validation/phase_N.json for full text) |
|---:|---|---|---|
| 0 | `MACF` 16-Byte Binary Message Bus & Blackboard Schema | **PARTIAL** | PARTIAL: Python reference probe functional checks passed (ok=True) on synthetic fixtures and local evidence is recorded in qualification/b08_core.json, but the full original criterion is not met. Blocking/partial gaps: sustained >1e6 messages/sec across 14 CPU threads NOT met (Python reference measured above); no genuine multi-writer process crash/OS crash injection; atomicity simulated at record level |
| 1 | 8S Kuramoto / Ising Consensus Coordinator (Theorems G & H) | **PASS** | PASS in Python reference scope on synthetic fixtures: all probe functional checks passed (probe ok=True) and local predicates of this gate were directly exercised in qualification/b08_core.json. Native/third-party/real-data scope limits remain documented in limitations.md. |
| 2 | Field-Local `WNT1` Transaction Coordinator & `QExactPersist` | **PARTIAL** | PARTIAL: Python reference probe functional checks passed (ok=True) on synthetic fixtures and local evidence is recorded in qualification/b08_core.json, but the full original criterion is not met. Blocking/partial gaps: sustained >1e6 messages/sec across 14 CPU threads NOT met (Python reference measured above); no genuine multi-writer process crash/OS crash injection; atomicity simulated at record level |
| 3 | Level 9 Stillness Detection & Level 11 Axiom Inversion | **PASS** | PASS in Python reference scope on synthetic fixtures: all probe functional checks passed (probe ok=True) and local predicates of this gate were directly exercised in qualification/b08_core.json. Native/third-party/real-data scope limits remain documented in limitations.md. |
| 4 | `L5 PDAP` Swarm Assay & Byzantine Fault-Injection Suite | **PARTIAL** | PARTIAL: Python reference probe functional checks passed (ok=True) on synthetic fixtures and local evidence is recorded in qualification/b08_core.json, but the full original criterion is not met. Blocking/partial gaps: sustained >1e6 messages/sec across 14 CPU threads NOT met (Python reference measured above); no genuine multi-writer process crash/OS crash injection; atomicity simulated at record level |
| 5 | Integration with Helios / `AFTERMARKvault` Agentic Workbench | **OPEN** | Auxiliary phase from v2.0 phase crosswalk (no G00 original gate criterion): summary/production-hold phase; PRODUCTION HOLD remains. |

## Probe summary
- Probe: `b08_core` · ok: `True`
- Notes: Swarm router disjoint keys, topology validation, atomic records, deadlock and Byzantine checks.
- Target misses / environment blockers (2):
  - sustained >1e6 messages/sec across 14 CPU threads NOT met (Python reference measured above)
  - no genuine multi-writer process crash/OS crash injection; atomicity simulated at record level

## Observed metrics (Python reference, full precision)
```json
{
  "byzantine_contained": true,
  "crash_simulations": 500,
  "deadlock_resolved_epoch": 2,
  "elapsed_s": 0.018317799986107275,
  "lost_updates": 0,
  "messages_processed": 70000,
  "msg_per_sec": 3821419.6056889985,
  "topologies_consensus": 1,
  "topologies_flagged": 42
}
```

## Verification results
- **Replay digest:** `33a651def1a14aa74ac5eb09b36f4ca2a53d4baa35c495a764302f042298e538`
- **Cold replays:** PASS (["33a651def1a14aa74ac5eb09b36f4ca2a53d4baa35c495a764302f042298e538", "33a651def1a14aa74ac5eb09b36f4ca2a53d4baa35c495a764302f042298e538", "33a651def1a14aa74ac5eb09b36f4ca2a53d4baa35c495a764302f042298e538"])
- **Pytest:** PASS — 10 passed, 0 failed (`logs/pytest.log`)
- **Preflight:** PASS — required 17/17; informational failures: ['c11_compiler_available', 'tex_toolchain_available', 'verilator_iverilog_available', 'tpm_or_hsm_available', 'linux_target_available', 'cuda_gpu_available'] (`preflight/report.json`)

## Honest interpretation
The Python reference demonstrates the local mechanics and fail-closed predicates recorded in the probe metrics on synthetic fixtures. PASS statuses are limited to directly exercised local predicates. Native, cross-OS, hardware, real-data, and third-party audit portions remain PARTIAL/BLOCKED/OPEN as listed in `limitations.md` and `failure-cards.md`. No card compliance is claimed.
