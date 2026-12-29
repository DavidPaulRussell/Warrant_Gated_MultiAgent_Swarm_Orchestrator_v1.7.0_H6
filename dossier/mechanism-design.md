# B08 — Mechanism Design (Reference Implementation)

## Execution model
- Single-process Python reference pipeline (`b08_core`) on deterministic synthetic fixtures.
- Shared primitives in `execution/_framework/core.py`: canonical JSON, SHA-256 hash-chain ledger, pure-Python RFC 8032 Ed25519 (RFC vector self-test in B13), Q31 fixed-point/`AffineLaw`, exact `Fraction` linear algebra (`det/solve/matvec/matmul`), TIFF writer/reader, software binary128 arithmetic.
- Probe qualification output: `qualification/b08_core.json` (full metrics incl. timing); phase evidence: `validation/phase_*.json`; timing-stripped digest: `validation/replay_baseline.json`.

## Checks exercised
Swarm router disjoint keys, topology validation, atomic records, deadlock and Byzantine checks.

Observed metrics:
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

## Determinism & replay
- Replay digest is SHA-256 over canonical JSON of: build id, spec SHA-256, static implementation bundle hashes, timing-stripped probe result, and phase statuses.
- Timing/unstable keys are recursively stripped (rule recorded in `config.json` → `determinism`).
- Three cold subprocess replays recompute the digest independently and must match the baseline; status stored in `validation/replay.json`.

## Boundary / contract
- `contract/boundary.schema.json`: wire contract with 16B header (mega) and PRP1 80 B / WNT1 96 B / RCP1 96 B sizes, exact Q31/Fraction numerics and Ed25519 warrant fields.
- `contract/errors.json`: disjoint `E_AUTH | E_TYPE | E_BOUND | E_CLOSURE` error space with fail-closed semantics.
- Wire contract is represented in Python models/schemas, not compiled C11/C# structs.
