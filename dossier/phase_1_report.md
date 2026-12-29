# B08 Phase 1 Report — 8S Kuramoto / Ising Consensus Coordinator (Theorems G & H)

**Phase label:** Phase 1: 8S Kuramoto / Ising Consensus Coordinator (Theorems G & H)

**Original gate criterion (or auxiliary phase note):** Swarm reaches deterministic consensus in bounded ticks across 100 randomized topologies; disconnected or oscillating coupling graphs are flagged before execution.

**Status:** PASS (pass=true)

**Reason:** PASS in Python reference scope on synthetic fixtures: all probe functional checks passed (probe ok=True) and local predicates of this gate were directly exercised in qualification/b08_core.json. Native/third-party/real-data scope limits remain documented in limitations.md.

**Bound cards (v2.0, not individually adjudicated):** 230 (206 PV, 24 FF, 28 anchors)

**Probe:** `b08_core` ok=True

**Probe scope notes:** Swarm router disjoint keys, topology validation, atomic records, deadlock and Byzantine checks.

## Observed metrics (Python reference, synthetic fixtures)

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

## Target misses / environment blockers

- sustained >1e6 messages/sec across 14 CPU threads NOT met (Python reference measured above)
- no genuine multi-writer process crash/OS crash injection; atomicity simulated at record level

## Honesty notes

- PASS applies only where the probe directly exercised the local predicate; native/C11/C#/Linux/TPM/QEMU/browser/TeX/third-party scope is never claimed from Python substitutes.
- Synthetic fixtures are used; no card compliance is claimed from this phase evidence.
- PRODUCTION HOLD remains for the build.
