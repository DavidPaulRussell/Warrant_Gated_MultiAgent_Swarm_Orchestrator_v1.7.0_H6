# B08 — Task Evidence & Card Traceability (RG4)

**Portfolio cards bound to B08:** 1129 total (985 Prompt Vault + 144 Finished Future) from 27 paired locations (15 PV + 12 FF).
**Anchors:** 81 · **Spine:** 247 · **Core:** 799 · **Context:** 2.

## Phase execution evidence

| Phase | Gate result | Evidence files | Key observed metrics |
|---:|---|---|---|
| 0 | PARTIAL | validation/phase_0.json, validation/phase_0_report.md, qualification/b08_core.json | probe ok=True; target_misses=2 |
| 1 | PASS | validation/phase_1.json, validation/phase_1_report.md, qualification/b08_core.json | probe ok=True; target_misses=2 |
| 2 | PARTIAL | validation/phase_2.json, validation/phase_2_report.md, qualification/b08_core.json | probe ok=True; target_misses=2 |
| 3 | PASS | validation/phase_3.json, validation/phase_3_report.md, qualification/b08_core.json | probe ok=True; target_misses=2 |
| 4 | PARTIAL | validation/phase_4.json, validation/phase_4_report.md, qualification/b08_core.json | probe ok=True; target_misses=2 |
| 5 | OPEN | validation/phase_5.json, validation/phase_5_report.md, qualification/b08_core.json | probe ok=True; target_misses=2 |

## Card compliance status (honest accounting)

- **0 of 1129 bound cards are claimed individually satisfied in this pass.** Execution validates B08 pipeline mechanics on synthetic fixtures, not the domain-specific acceptance checks of paired cards.
- **All 81 anchors** are listed below with phase/stage/RG binding. Keyword pre-screen only: 65 have a generic-control keyword hit and 16 do not. **Pre-screen is a triage aid, not evidence.** All 81 anchors remain OPEN — not individually adjudicated.
- **Spine rows (247)**: Prompt-Vault universal SHEP controls repeated across locations plus Finished Future lifecycle controls. Their intent is reflected at RG-gate level; individual card compliance remains OPEN.
- **Core/Context cards (801)** remain registered in v2.0 `registry/cards.csv`; not individually adjudicated.
- **External locators** inside cards (URLs/raw paths) were not dereferenced: `PRIMARY_SOURCE_UNVERIFIED`.

Keyword pre-screen summary by phase (triage aid only):

| Phase | Anchors | Generic-control keyword hit (not compliance) | No keyword hit |
|---:|---:|---:|---:|
| 0 | 16 | 9 | 7 |
| 1 | 28 | 27 | 1 |
| 2 | 13 | 12 | 1 |
| 3 | 5 | 3 | 2 |
| 4 | 14 | 11 | 3 |
| 5 | 5 | 3 | 2 |

### Anchor disposition appendix (all OPEN - not individually adjudicated)

| Card | Src | Programme/Location | Title | Phase | Stage / RG | Status | Pre-screen signal |
|---|---|---|---|---:|---|---|---|
| `SHEP:06780/C013` | PV | P11943 Verified multi-agent orchestration | Task decomposition planner | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:06780/C018` | PV | P11943 Verified multi-agent orchestration | Coordination state store | 2 | S6_BUILD / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:06780/C023` | PV | P11943 Verified multi-agent orchestration | Hierarchical delegation path | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:04094/C013` | PV | P06812 Multi-agent coordination patterns | Task decomposition planner | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:04094/C016` | PV | P06812 Multi-agent coordination patterns | Agent spawning controller | 3 | S7_INTEGRATE / RG5 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:04094/C023` | PV | P06812 Multi-agent coordination patterns | Hierarchical delegation path | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:04093/C013` | PV | P06811 Multi-agent coordination mode | Task decomposition planner | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:04093/C016` | PV | P06811 Multi-agent coordination mode | Agent spawning controller | 3 | S7_INTEGRATE / RG5 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:04093/C023` | PV | P06811 Multi-agent coordination mode | Hierarchical delegation path | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:04091/C013` | PV | P06808 Multi-agent collaboration scaling | Task decomposition planner | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:04091/C018` | PV | P06808 Multi-agent collaboration scaling | Coordination state store | 2 | S6_BUILD / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:04091/C023` | PV | P06808 Multi-agent collaboration scaling | Hierarchical delegation path | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:04090/C013` | PV | P06807 Multi-agent collaboration mechanisms | Task decomposition planner | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:04090/C018` | PV | P06807 Multi-agent collaboration mechanisms | Coordination state store | 2 | S6_BUILD / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:04090/C023` | PV | P06807 Multi-agent collaboration mechanisms | Hierarchical delegation path | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:04106/C013` | PV | P06824 multi-agent-orchestrator | Task decomposition planner | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:04106/C018` | PV | P06824 multi-agent-orchestrator | Coordination state store | 2 | S6_BUILD / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:04106/C023` | PV | P06824 multi-agent-orchestrator | Hierarchical delegation path | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:00731/C013` | PV | P01263 Building multi-agent systems | Task decomposition planner | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:00731/C018` | PV | P01263 Building multi-agent systems | Coordination state store | 2 | S6_BUILD / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:00731/C023` | PV | P01263 Building multi-agent systems | Hierarchical delegation path | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:00133/C013` | PV | P00284 Agent swarms | Task decomposition planner | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:00133/C018` | PV | P00284 Agent swarms | Coordination state store | 2 | S6_BUILD / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:00133/C033` | PV | P00284 Agent swarms | Deadlock detector | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `TOPIC:T26-C078-S08` | PV | P03065 Emergent coordination | Investigate candidate causes | 2 | S6_BUILD / RG4 | OPEN | keyword pre-screen hit: 'gate' (NOT compliance evidence) |
| `TOPIC:T26-C078-S09` | PV | P03065 Emergent coordination | Test the response | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'proof' (NOT compliance evidence) |
| `TOPIC:T26-C078-S12` | PV | P03065 Emergent coordination | Validate independently | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'proof' (NOT compliance evidence) |
| `TOPIC:T02-C018-S08` | PV | P04822 Individual reward allocation | Develop the argument or finite check | 2 | S6_BUILD / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `TOPIC:T02-C018-S12` | PV | P04822 Individual reward allocation | Validate independently | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `TOPIC:T02-C018-S15` | PV | P04822 Individual reward allocation | Package the evidence | 5 | S10_HANDOFF / RG8 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `TOPIC:T32-C075-S02` | PV | P06288 Memory-access orchestration | Prepare the prerequisite case | 0 | S4_PREP / RG3 | OPEN | keyword pre-screen hit: 'proof' (NOT compliance evidence) |
| `TOPIC:T32-C075-S04` | PV | P06288 Memory-access orchestration | Carry out the topic-specific work | 2 | S6_BUILD / RG4 | OPEN | keyword pre-screen hit: 'proof' (NOT compliance evidence) |
| `TOPIC:T32-C075-S12` | PV | P06288 Memory-access orchestration | Validate independently | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'proof' (NOT compliance evidence) |
| `TOPIC:T02-C029-S04` | PV | P06856 Multi-stage interaction | Carry out the topic-specific work | 2 | S6_BUILD / RG4 | OPEN | keyword pre-screen hit: 'proof' (NOT compliance evidence) |
| `TOPIC:T02-C029-S06` | PV | P06856 Multi-stage interaction | Write stage entry and exit rules | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'proof' (NOT compliance evidence) |
| `TOPIC:T02-C029-S08` | PV | P06856 Multi-stage interaction | Rehearse interruption and failure | 2 | S6_BUILD / RG4 | OPEN | keyword pre-screen hit: 'rollback' (NOT compliance evidence) |
| `COMP:P0087-01` | PV | P07951 PathGen-1.6M: 1.6 Million Pathology Image-text Pairs Generation through Multi-agent Collaboration | Selection of slide patches | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'audit' (NOT compliance evidence) |
| `COMP:P0087-02` | PV | P07951 PathGen-1.6M: 1.6 Million Pathology Image-text Pairs Generation through Multi-agent Collaboration | Caption generation | 2 | S6_BUILD / RG4 | OPEN | keyword pre-screen hit: 'audit' (NOT compliance evidence) |
| `COMP:P0087-03` | PV | P07951 PathGen-1.6M: 1.6 Million Pathology Image-text Pairs Generation through Multi-agent Collaboration | Caption refinement | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'audit' (NOT compliance evidence) |
| `COMP:P0333-01` | PV | P03186 eQMARL: Entangled Quantum Multi-Agent Reinforcement Learning for Distributed Cooperation over Quantum Channels | Distributed actors | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'fail' (NOT compliance evidence) |
| `COMP:P0333-02` | PV | P03186 eQMARL: Entangled Quantum Multi-Agent Reinforcement Learning for Distributed Cooperation over Quantum Channels | Entangled split critic | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'test' (NOT compliance evidence) |
| `COMP:P0333-03` | PV | P03186 eQMARL: Entangled Quantum Multi-Agent Reinforcement Learning for Distributed Cooperation over Quantum Channels | Local observation encoders | 3 | S7_INTEGRATE / RG5 | OPEN | no keyword hit |
| `PORT:C1502.002.T07` | PV | P12412 Write-to-temporary-file workflow | Verify preservation and invariants | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `PORT:C1502.003.T07` | PV | P12412 Write-to-temporary-file workflow | Verify preservation and invariants | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `PORT:C1502.006.T07` | PV | P12412 Write-to-temporary-file workflow | Verify preservation and invariants | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `D00361/C007` | FF | D00361 Audited autonomy escalation in tool protocols — Agent2Agent protocol (A2A) x AnyTool | Ownership, RACI and cadence | 2 | S6_BUILD / RG4 | OPEN | no keyword hit |
| `D00361/C009` | FF | D00361 Audited autonomy escalation in tool protocols — Agent2Agent protocol (A2A) x AnyTool | Cross-collection consistency audit | 3 | S7_INTEGRATE / RG5 | OPEN | keyword pre-screen hit: 'audit' (NOT compliance evidence) |
| `D00361/C011` | FF | D00361 Audited autonomy escalation in tool protocols — Agent2Agent protocol (A2A) x AnyTool | Milestone review and gate board | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'gate' (NOT compliance evidence) |
| `D00363/C001` | FF | D00363 Receipt-bearing provenance in tool protocols — Agent Communication Protocol (ACP) x A2A Artifacts | Agent Communication Protocol (ACP) ∘ A2A Artifacts: fusion scope and composition thesis | 0 | S1_SCOPE / RG0 | OPEN | keyword pre-screen hit: 'bound' (NOT compliance evidence) |
| `D00363/C003` | FF | D00363 Receipt-bearing provenance in tool protocols — Agent Communication Protocol (ACP) x A2A Artifacts | Agent Communication Protocol (ACP)→A2A Artifacts composition seam specification | 0 | S3_BOUNDARY / RG2 | OPEN | no keyword hit |
| `D00363/C004` | FF | D00363 Receipt-bearing provenance in tool protocols — Agent Communication Protocol (ACP) x A2A Artifacts | Agent Communication Protocol (ACP)→A2A Artifacts adapter and impedance-matching layer | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'test' (NOT compliance evidence) |
| `D00001/C003` | FF | D00001 Audited autonomy escalation in agent runtimes — ACU x AIOS | ACU→AIOS composition seam specification | 0 | S3_BOUNDARY / RG2 | OPEN | no keyword hit |
| `D00001/C006` | FF | D00001 Audited autonomy escalation in agent runtimes — ACU x AIOS | Control-flow and scheduling semantics | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'bound' (NOT compliance evidence) |
| `D00001/C008` | FF | D00001 Audited autonomy escalation in agent runtimes — ACU x AIOS | Failure propagation and compensation | 5 | S9_HARDEN / RG7 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `D00134/C001` | FF | D00134 Multi-agent economic protocol in code-agent toolchains — Agent2Agent protocol (A2A) x API-Bank | Envelope question and operating-point definition | 0 | S1_SCOPE / RG0 | OPEN | no keyword hit |
| `D00134/C009` | FF | D00134 Multi-agent economic protocol in code-agent toolchains — Agent2Agent protocol (A2A) x API-Bank | Degenerate-regime detection | 3 | S7_INTEGRATE / RG5 | OPEN | no keyword hit |
| `D00134/C010` | FF | D00134 Multi-agent economic protocol in code-agent toolchains — Agent2Agent protocol (A2A) x API-Bank | Portability across hardware and stack | 4 | S8_VERIFY / RG6 | OPEN | no keyword hit |
| `D00374/C003` | FF | D00374 Multi-agent economic protocol in tool protocols — A2A Artifacts x Advanced tool use | Rung 1: adaptation and checkpoint lineage | 0 | S3_BOUNDARY / RG2 | OPEN | keyword pre-screen hit: 'reject' (NOT compliance evidence) |
| `D00374/C004` | FF | D00374 Multi-agent economic protocol in tool protocols — A2A Artifacts x Advanced tool use | Rung 2: serving runtime and kernels | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'test' (NOT compliance evidence) |
| `D00374/C008` | FF | D00374 Multi-agent economic protocol in tool protocols — A2A Artifacts x Advanced tool use | Throughput, latency, and cost ladder | 5 | S9_HARDEN / RG7 | OPEN | no keyword hit |
| `D00366/C003` | FF | D00366 Forgetting-resistant lifelong adaptation in tool protocols — Agent2Agent protocol (A2A) x AnyTool | Rung 1: adaptation and checkpoint lineage | 0 | S3_BOUNDARY / RG2 | OPEN | keyword pre-screen hit: 'reject' (NOT compliance evidence) |
| `D00366/C004` | FF | D00366 Forgetting-resistant lifelong adaptation in tool protocols — Agent2Agent protocol (A2A) x AnyTool | Rung 2: serving runtime and kernels | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'test' (NOT compliance evidence) |
| `D00366/C008` | FF | D00366 Forgetting-resistant lifelong adaptation in tool protocols — Agent2Agent protocol (A2A) x AnyTool | Throughput, latency, and cost ladder | 5 | S9_HARDEN / RG7 | OPEN | no keyword hit |
| `D00121/C005` | FF | D00121 Audited autonomy escalation in code-agent toolchains — Aider x AIDE | Scoring function and judge validation | 0 | S4_PREP / RG3 | OPEN | keyword pre-screen hit: 'fail' (NOT compliance evidence) |
| `D00121/C010` | FF | D00121 Audited autonomy escalation in code-agent toolchains — Aider x AIDE | Heterogeneity and subgroup analysis | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'test' (NOT compliance evidence) |
| `D00121/C011` | FF | D00121 Audited autonomy escalation in code-agent toolchains — Aider x AIDE | Threats to validity and adversarial review | 4 | S8_VERIFY / RG6 | OPEN | no keyword hit |
| `D00368/C005` | FF | D00368 Interpretability-native design in tool protocols — Agent Communication Protocol (ACP) x A2A Artifacts | Estimator construction and identifiability | 0 | S4_PREP / RG3 | OPEN | keyword pre-screen hit: 'bound' (NOT compliance evidence) |
| `D00368/C006` | FF | D00368 Interpretability-native design in tool protocols — Agent Communication Protocol (ACP) x A2A Artifacts | Simulation of the formal model | 1 | S5_MECHANISM / RG4 | OPEN | no keyword hit |
| `D00368/C008` | FF | D00368 Interpretability-native design in tool protocols — Agent Communication Protocol (ACP) x A2A Artifacts | Measurement campaign on A2A Artifacts | 5 | S9_HARDEN / RG7 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `D00373/C002` | FF | D00373 Million-step persistence in tool protocols — Agent Communication Protocol (ACP) x A2A Artifacts | Contender specification: Agent Communication Protocol (ACP), A2A Artifacts, and ablations | 0 | S2_SOURCE / RG1 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `D00373/C005` | FF | D00373 Million-step persistence in tool protocols — Agent Communication Protocol (ACP) x A2A Artifacts | Scoring function and judge validation | 0 | S4_PREP / RG3 | OPEN | keyword pre-screen hit: 'fail' (NOT compliance evidence) |
| `D00373/C010` | FF | D00373 Million-step persistence in tool protocols — Agent Communication Protocol (ACP) x A2A Artifacts | Heterogeneity and subgroup analysis | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'test' (NOT compliance evidence) |
| `D00378/C001` | FF | D00378 Hard real-time streaming in tool protocols — Agent Communication Protocol (ACP) x A2A Artifacts | Envelope question and operating-point definition | 0 | S1_SCOPE / RG0 | OPEN | no keyword hit |
| `D00378/C003` | FF | D00378 Hard real-time streaming in tool protocols — Agent Communication Protocol (ACP) x A2A Artifacts | Efficiency mechanism inventory (A2A Artifacts) | 0 | S3_BOUNDARY / RG2 | OPEN | keyword pre-screen hit: 'test' (NOT compliance evidence) |
| `D00378/C010` | FF | D00378 Hard real-time streaming in tool protocols — Agent Communication Protocol (ACP) x A2A Artifacts | Portability across hardware and stack | 4 | S8_VERIFY / RG6 | OPEN | no keyword hit |
| `D00241/C005` | FF | D00241 Audited autonomy escalation in embodied robot policies — 3D Diffusion Policy x AI for software engineering | Instrumented arena and isolation | 0 | S4_PREP / RG3 | OPEN | no keyword hit |
| `D00241/C006` | FF | D00241 Audited autonomy escalation in embodied robot policies — 3D Diffusion Policy x AI for software engineering | Success adjudication oracle | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'fail' (NOT compliance evidence) |
| `D00241/C011` | FF | D00241 Audited autonomy escalation in embodied robot policies — 3D Diffusion Policy x AI for software engineering | Challenge-replay and red-team protocol | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'bound' (NOT compliance evidence) |
| `D00371/C002` | FF | D00371 Neurosymbolic specification mining in tool protocols — Agent2Agent protocol (A2A) x AnyTool | Agent2Agent protocol (A2A) and AnyTool: interface archaeology and version registry | 0 | S2_SOURCE / RG1 | OPEN | no keyword hit |
| `D00371/C003` | FF | D00371 Neurosymbolic specification mining in tool protocols — Agent2Agent protocol (A2A) x AnyTool | Agent2Agent protocol (A2A)→AnyTool composition seam specification | 0 | S3_BOUNDARY / RG2 | OPEN | no keyword hit |
| `D00371/C004` | FF | D00371 Neurosymbolic specification mining in tool protocols — Agent2Agent protocol (A2A) x AnyTool | Agent2Agent protocol (A2A)→AnyTool adapter and impedance-matching layer | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'test' (NOT compliance evidence) |
