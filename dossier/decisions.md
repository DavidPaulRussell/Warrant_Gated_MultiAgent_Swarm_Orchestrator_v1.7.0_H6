# B08 — Decisions Log

1. **Reference language.** Implemented as a deterministic single-process Python reference on synthetic fixtures because no C/C++/C#/wasm/Verilog/TeX toolchain is present in this environment for B08. Native claims are not made.
2. **Honest gate labeling.** P0:PARTIAL / P1:PASS / P2:PARTIAL / P3:PASS / P4:PARTIAL / P5:OPEN. PASS only if the probe directly exercised the local predicate; PARTIAL/BLOCKED/OPEN reflect missing native, real-data, hardware, or audit scope.
3. **Synthetic fixtures.** All 20 expected fixtures and probe workloads are synthetic and deterministic (seeded by build key and fixed seed); outputs are recomputable and hashed in `fixtures/expected.jsonl`.
4. **Digest design.** Replay digest hashes canonical static bundle + spec SHA-256 + timing-stripped probe result + phase statuses; unstable timing/memory keys are recursively stripped per `config.json` determinism rule. Three cold subprocess replays must match.
5. **Crypto.** Pure-Python RFC 8032 Ed25519 with RFC 8032 vector self-test in B13; SHA-256 hash-chain journal for traces/receipts; no external keys or network.
6. **Boundary / errors.** Contract encodes 16B header + PRP1 80B / WNT1 96B / RCP1 96B and disjoint E_AUTH/E_TYPE/E_BOUND/E_CLOSURE fail-closed errors. Python schemas are not compiled C structs.
7. **Card accounting.** 0 of 1129 bound cards claimed individually satisfied; anchors listed with keyword pre-screen only as triage, all OPEN; 81-anchor scale differs by build per v2.0 provenance.
8. **Finished Future handling.** Archive-reported FF verdicts are context only, not transferred as evidence. External locators flagged PRIMARY_SOURCE_UNVERIFIED.
9. **Production hold.** Not lifted; auxiliary crosswalk phases without G00 criteria remain OPEN; explicit operator approve and external audit absent.
10. **Probe scope.** Swarm router disjoint keys, topology validation, atomic records, deadlock and Byzantine checks.
