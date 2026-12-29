# B08 Phase 0 Report — `MACF` 16-Byte Binary Message Bus & Blackboard Schema

**Phase label:** Phase 0: `MACF` 16-Byte Binary Message Bus & Blackboard Schema

**Original gate criterion (or auxiliary phase note):** Sustained throughput $> 10^6$ `MacfDistill16` messages/sec across 14 CPU threads with zero lock contention on disjoint $K(a,f)$ keys.

**Status:** PARTIAL (pass=false)

**Reason:** PARTIAL: Python reference probe functional checks passed (ok=True) on synthetic fixtures and local evidence is recorded in qualification/b08_core.json, but the full original criterion is not met. Blocking/partial gaps: sustained >1e6 messages/sec across 14 CPU threads NOT met (Python reference measured above); no genuine multi-writer process crash/OS crash injection; atomicity simulated at record level

**Bound cards (v2.0, not individually adjudicated):** 156 (108 PV, 48 FF, 16 anchors)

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
