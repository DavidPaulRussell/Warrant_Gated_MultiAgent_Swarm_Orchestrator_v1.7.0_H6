# B08 — Warrant_Gated_MultiAgent_Swarm_Orchestrator

**Title:** Warrant-Gated Multi-Agent Swarm Orchestrator (`MACF` Consensus Fabric + Field-Local Locks)
**Doc ID:** `MPW-UMF-8S-008` · **Spec:** `08_Warrant_Gated_MultiAgent_Swarm_Orchestrator_Master_Prompt_Workflow.md` · **Spec SHA-256:** `2de0f5bc8f9acef8d5c13ec828e064986fc035022ed53be8126c8bcb374550c2`
**Execution ID:** `B08-refimpl-python-1.0.0` · **Mode:** Python reference implementation on synthetic fixtures (Windows x64, Python 3.15.2)
**Status:** EXECUTED (Python reference scope, honest gate labeling); **PRODUCTION HOLD remains**.

## What this build is
Warrant-gated multi-agent swarm orchestrator: 14-worker disjoint-key routing, 100-topology consensus/oscillation checks, simulated multi-writer crash recovery, deadlock escalation and Byzantine containment.

## Phase / gate summary
| Phase | Short title | Gate criterion present | Status | Bound cards |
|---:|---|:---:|---|---:|
| 0 | `MACF` 16-Byte Binary Message Bus & Blackboard Schema | yes | **PARTIAL** | 156 |
| 1 | 8S Kuramoto / Ising Consensus Coordinator (Theorems G & H) | yes | **PASS** | 230 |
| 2 | Field-Local `WNT1` Transaction Coordinator & `QExactPersist` | yes | **PARTIAL** | 311 |
| 3 | Level 9 Stillness Detection & Level 11 Axiom Inversion | yes | **PASS** | 134 |
| 4 | `L5 PDAP` Swarm Assay & Byzantine Fault-Injection Suite | yes | **PARTIAL** | 174 |
| 5 | Integration with Helios / `AFTERMARKvault` Agentic Workbench | no (auxiliary) | **OPEN** | 124 |

Gate summary (G00 gate phases only): PASS=2, PARTIAL=3, BLOCKED=0, OPEN=0 of 5.
Auxiliary crosswalk phases without G00 criteria are OPEN and do not alter the gate tally.

## Reproduce / verify
- Run pipeline: `python src/run_b08.py` (cwd = build folder)
- Cold replay: `python src/replay_b08.py --out verification/replay/run1/digest.json`
- Preflight: `python src/preflight_b08.py`
- Tests: `python -m pytest tests/test_b08.py -q`
- Reports: `python src/write_reports_b08.py`

## Key evidence
- Timing-stripped replay digest: `33a651def1a14aa74ac5eb09b36f4ca2a53d4baa35c495a764302f042298e538` (3 cold replays: PASS)
- Tests: PASS (10 passed, log `logs/pytest.log`)
- Preflight: PASS (17/17 required; informational failures: ['c11_compiler_available', 'tex_toolchain_available', 'verilator_iverilog_available', 'tpm_or_hsm_available', 'linux_target_available', 'cuda_gpu_available'])
- Dossier: `dossier/` (flattened key evidence) · Checksums: `SHA256SUMS.txt`
- Source register: `registry/source-register.md` · Honest accounting: `task-evidence.md` (**0 of 1129 bound cards claimed satisfied**)
- Failure cards: `failure-cards.md` · Limitations: `limitations.md`

## Honesty boundary
Python reference only; native C11/C#/ARM64/Linux/TPM/QEMU/FPGA/browser/TeX/third-party audits are NOT executed unless explicitly shown as local evidence. Timing-stripped digest replays are reproducible; wall-clock figures are single-host indicative. Finished Future archive verdicts are context only and were not used as evidence. PRODUCTION HOLD is not lifted.
