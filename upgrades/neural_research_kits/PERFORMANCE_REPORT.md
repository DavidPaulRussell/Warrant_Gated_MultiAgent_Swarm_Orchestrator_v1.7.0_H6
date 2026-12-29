# Neural Upgrade Performance Report - B08_Warrant_Gated_MultiAgent_Swarm_Orchestrator

Host-local microbenchmark of the exact 2-state Q31 affine evaluation workload used by the
B01/B02 reference core. Only correctness (bit-exact parity) is part of stable upgrade results;
timings below are informational and can vary with host load.

- Workload source: `build_fixture_affine_records`
- Vectors: 20 (fixture parity vectors: 20)
- Evaluations per trial: 30000 x 3 trials (median reported)
- Python: 3.15.2 on Windows-11-10.0.26300-SP0

| Evaluator | Median seconds | Evaluations/sec | Speedup vs baseline | Bit-exact parity |
|---|---:|---:|---:|---|
| Baseline generic term-loop evaluator | 0.042528 | 705420.9 | 1.000x | yes (20/20) |
| Compiled straight-line evaluator (uncached) | 0.017574 | 1707047.8 | 2.420x | yes (20/20) |
| Compiled evaluator + memo cache | 0.004271 | 7024116.2 | 9.957x | yes (20/20) |

The memo cache used at most 20 entries for the 20 distinct workload vectors; uncached compiled
speedup reflects specialization (loop/term-dispatch removal) and cached speedup reflects repeated
fixture-pattern reuse. These are host-local Python reference measurements; no native or hardware
acceleration is claimed.
