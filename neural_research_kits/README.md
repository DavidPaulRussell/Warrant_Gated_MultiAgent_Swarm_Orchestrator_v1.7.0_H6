# Neural Research Kits (Repository Integration Package)

Package version: **1.7.0** – release line **`v1.7.0-neural-kits-hardened`** (hardening revision H6).

This package exposes the additive neural research-kit upgrade as a normal Python
library for this repository. The canonical kit runtime, vendored data, witnesses
and reports remain untouched under:

`upgrades/neural_research_kits/`

No original build file, digest, gate label, or `SHA256SUMS.txt` entry was modified.

## Requirements

- Python 3.10+ (standard library for this package; `pytest` for tests)
- Node.js 18+ for running the JavaScript kit adapter and JS syntax audit
- No npm/pip packages are needed by the kit runtimes themselves

Node is resolved from `NEURAL_KITS_NODE` first, then `PATH`.

## Quick start

```python
from neural_research_kits import (
    apply_all, stable_digest, CompiledAffineLaw, GenericAffineLaw,
    build_context, integration_matrix, audit_repository,
    verify_vendor, verify_original_manifest,
)

assert verify_vendor()["ok"]
assert verify_original_manifest()["ok"]
assert audit_repository()["ok"]

app = apply_all()                     # runs the read-only 12-kit Node adapter
print(app["kits_passed"], app["kits_failed"], stable_digest(app))

law = CompiledAffineLaw()             # optional drop-in affine evaluator
generic = GenericAffineLaw()
assert law.evaluate((123, -456), 789) == generic.evaluate((123, -456), 789)
```

## CLI

```sh
python -m neural_research_kits version
python -m neural_research_kits verify
python -m neural_research_kits apply --quiet --check-stored
python -m neural_research_kits audit --summary
python -m neural_research_kits audit --files > audit_files.json
python -m neural_research_kits matrix
python -m neural_research_kits context
python -m neural_research_kits benchmark
```

`verify`, `apply`, and `audit` are read-only and do not rewrite tracked sidecar
reports. To regenerate sidecar reports manually (timing values will change), run
the canonical scripts in `upgrades/neural_research_kits/` from that directory:

```sh
python apply_kits.py
node apply_kits.js
```

## Original build test suite in a standalone repository

`tests/test_neural_kits.py` is standalone and needs only Python + Node. The
original `tests/test_<build>.py` files (B03-B41 and MSA-MSE) import the shared
`_framework` package and read workspace assets such as `work/specs.json`,
`attachment_extracted/`, and `deliverables/UMF8S_SI_Vault_Build_Portfolio_v2.0/`.
If this repository is checked out alone, those imports/assets are absent and the
original suite cannot be collected unless the workspace layout is restored.

The CI template therefore runs the integration tests unconditionally and runs the
full original suite only when `UMF8S_WORKSPACE` points at a prepared workspace or
when `_framework` and `work/specs.json` are present in the checkout. B01/B02 have
self-contained original tests and can run the full suite directly.

## Files

- `runner.py` - package API around the sidecar adapter, strict manifest checks and stable digests
- `affine.py` - compiled/memoized affine evaluator with strict validation, parity and benchmark helpers
- `audit.py` - end-to-end static parser/integrity audit (JSON/JSONL, Python, JS, YAML, Markdown, SHA manifests)
- `bindings.py` - build profile, per-kit integration matrix and capability hooks
- `__main__.py` - read-only CLI
- `PROVENANCE.md` - source kit provenance, hashes and redistribution note
- `INTEGRATION_MATRIX.md` - per-build mapping matrix for all 12 kits + affine evaluator
- `../HARDENED_LOCATION_AUDIT.md`, `../hardened_location_audit.json` - generated per-location end-to-end line-by-line audit report and file records
- `../CHANGELOG.md` - repository integration change record

## Optional integration policy

All hooks in this package are optional and opt-in. The original build path remains
the default and reproducible reference path. The affine evaluator is a drop-in
candidate for the B01/B02 reference law interface; other kits expose bounded
domain hooks documented in `INTEGRATION_MATRIX.md` and must be validated per
build before enabling in a runtime path.

## Hardened revision notes (1.6.0 / H5 + prior H4/H3/H2/H1)

- Complete file-accounting coverage: every audited file must be covered by one
  of the four SHA-256 manifests or be a declared manifest root/generated audit
  artifact; each file record carries `accounted_by` provenance and report schema
  is `neural-kit-audit/v5`.
- Strict JSONL blank-line rejection and strict CSV parsing (`strict=True`).
- `verify_sha_manifest()` exposes validated manifest `paths` for reuse.
- Per-file SHA-256 digest and line metrics (encoding, tabs, trailing whitespace,
  max line length, non-ASCII and zero-width-character lines) are recorded for
  every file; UTF-16-BOM logs are line-audited; binary files are explicitly
  skipped with a digest.
- Python files are AST-parsed and byte-compiled; YAML uses a unique-key loader
  rejecting duplicate mapping keys; manifest parsing rejects blank lines,
  control characters, trailing-dot/space components and case-insensitive
  path collisions.
- Integration manifest validation now uses strict parsing rather than skipping
  malformed lines; report schema is `neural-kit-audit/v4`.
- Added per-location line-by-line file records (`audit --files`,
  `hardened_location_audit.json`, `HARDENED_LOCATION_AUDIT.md`): every file is
  recorded with type, bytes, line count, line endings, per-line NUL/control/tab
  checks and parse/check status; totals are aggregated per text kind.
- Hardened vendor manifest bytes/SHA field type checks and malformed-manifest
  error handling.
- Per-location integration checksum manifests cover the generated audit reports.
- Strict SHA-256 manifest parser rejects malformed lines, duplicate paths,
  absolute/traversal paths, missing files and hash mismatches.
- Vendor manifest validation checks kit order, file counts, byte counts,
  hashes and unlisted files.
- Adapter output validation checks build name, kit list/order, 12/12 PASS status,
  vendor manifest SHA and vendor file count.
- Affine evaluator rejects non-integer/bool/out-of-range terms, invalid cache sizes,
  non-standard JSON constants in digests and malformed inputs.
- `audit` validates all JSON/JSONL (duplicate keys and NaN/Infinity rejected),
  Python AST, JavaScript syntax, YAML workflows (quoted `on` keys), Markdown code
  fences/generated local links, CSV shape and every SHA manifest in the repository.

## Honest scope

The kits are bounded deterministic offline neural-circuit experiments. They do
not establish general intelligence, general language or physics competence, or
unqualified research claims. Active-learning results are conditional on the
kit's candidate family and bounded audit. The affine layer is a Python
specialization/memoization; no native or hardware acceleration is claimed.

Original gate statuses, 0-satisfied-card status and PRODUCTION HOLD remain
unchanged. See `PROVENANCE.md` before redistributing any vendored kit code —
the supplied kit folders contain no `LICENSE` file.
