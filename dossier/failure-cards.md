# B08 — Failure Cards

Each environment gap or unmet quantitative target from the probe is recorded below. PRODUCTION HOLD remains until native/real-data/audit gaps are closed.

## FC-B08-01 — Unmet / blocked target

- **Status:** OPEN (honest gap, not worked around with a substitute claim)
- **Description:** sustained >1e6 messages/sec across 14 CPU threads NOT met (Python reference measured above)
- **Evidence:** `qualification/b08_core.json`, `limitations.md`, `validation/phase_*.json`
- **Next action:** See `next-iteration-plan.md`; acquire the required native toolchain/hardware/real dataset/auditor and rerun with direct evidence.

## FC-B08-02 — Unmet / blocked target

- **Status:** OPEN (honest gap, not worked around with a substitute claim)
- **Description:** no genuine multi-writer process crash/OS crash injection; atomicity simulated at record level
- **Evidence:** `qualification/b08_core.json`, `limitations.md`, `validation/phase_*.json`
- **Next action:** See `next-iteration-plan.md`; acquire the required native toolchain/hardware/real dataset/auditor and rerun with direct evidence.

## FC-B08-99 — Production hold

- **Status:** OPEN
- **Description:** PRODUCTION HOLD remains; not all G00/SQG gates are green and no external audit/certification was performed.
- **Evidence:** results.md, preflight/report.json, validation/phase_*.json
- **Next action:** Complete next-iteration-plan and obtain explicit operator approve under RFC-UMF-SI-001.
