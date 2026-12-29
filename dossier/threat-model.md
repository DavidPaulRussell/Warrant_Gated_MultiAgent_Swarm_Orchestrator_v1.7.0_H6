# B08 — Threat Model

| Threat | Attacker goal | Mitigation evidenced in probe | Residual risk |
|---|---|---|---|
| Forged/unsigned/unauthorized request | Bypass authority or mint receipt | Ed25519 verification / typed E_AUTH rejection / fail-closed gates | Python key isolation and side-channel resistance not evaluated; no HSM |
| Corrupted/backdated/replayed state | Undermine history or monotonicity | Hash-chain ledger verification, epoch checks, stale-handle generation checks, truncation detection | Software model only; no hardware monotonic counter/TPM |
| Tampered artifact / cartridge / image | Inject malicious logic or data | SHA-256/Ed25519 integrity checks; tamper detection probe checks | Native loader/parser ASan/UBSan fuzz not run (except scaled Python parser checks) |
| Numeric overflow / NaN / drift | Produce invalid decisions silently | Exact integer/Fraction arithmetic, float-free state checks, bounds anomalies | Real hardware acceleration/rounding modes not exercised |
| Unbounded/cyclic/ill-typed input | Resource exhaustion / logic confusion | Cycle/type/bound checks raising E_TYPE/E_BOUND | Worst-case native WCET not measured |
| Data leakage / witness exposure | Extract private positions or witnesses | Buffer-hygiene proxy, aggregate/blinded checks, static error responses without witness bits | No TEE; witness-carrying prototype is NOT zero-knowledge; clean-room memory dump not proven |
| T14 / unstructured input smuggling | Force unsupported data through formal path | Quarantine/T14 classification and rejection/flagging | Synthetic unstructured controls; no real corpus |
| Supply chain / environment | Untrusted dependency or egress | Stdlib-only probe imports where audited, zero-network probes, offline Ed25519 | No full SBOM/COTS audit; OS-level egress monitoring not executed |

**Scope caveat:** This threat model covers local Python reference mechanics on synthetic fixtures only. PRODUCTION HOLD remains.
