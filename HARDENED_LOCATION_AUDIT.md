# Hardened Location Audit - B08_Warrant_Gated_MultiAgent_Swarm_Orchestrator

- Package version: **1.7.0** / release line **`v1.7.0-neural-kits-hardened`** / hardening revision **H6**
- Audit schema: **`neural-kit-audit/v7`**
- Audit result: **PASS**
- Blocking issues: **0**; warnings: **24**
- Files audited: **177** (1,578,427 bytes; 177 file records; **76,066** text lines)
- Manifest file accounting: **177/177** files covered by checksum manifests or declared manifest-root/generated artifacts; unaccounted **0**
- Per-file SHA-256 digests recorded: **177** (hash algorithm: `sha256`)
- Encoding detail: UTF-16 text logs line-audited: 0; binary/other skipped: 0
- Line metrics: trailing-whitespace lines 0, non-ASCII lines 290, zero-width-character lines 0, max line length 674
- Text parse totals: JSON 58, JSONL 2 (51 records), Python 13 (13 byte-compiled), JavaScript 26/26, YAML 1/1 (unique-key loader), Markdown 64, CSV 0, SHA manifests 4
- Security scan (AST Python + comment-aware JS + secrets): **1** finding(s)

## Integrity checks

| Check | Result |
|---|---|
| Vendor manifest (59 files / 12 kits) | PASS |
| Sidecar evidence and manifests | PASS |
| Original build SHA256SUMS.txt | PASS |
| Cross-document version consistency | PASS |
| Full file accounting (all files covered) | PASS |
| File-level/per-line audit + per-file SHA-256 | PASS |

### SHA-256 manifests verified

| Manifest | Entries | Files checked | Ephemeral skipped | Result | Problems |
|---|---:|---:|---:|---|---|
| `SHA256SUMS.txt` | 87 | 87 | 0 | PASS |  |
| `SHA256SUMS_NEURAL_UPGRADE.txt` | 70 | 70 | 0 | PASS |  |
| `SHA256SUMS_REPO_INTEGRATION.txt` | 17 | 17 | 0 | PASS |  |
| `upgrades/neural_research_kits/SHA256SUMS_UPGRADE.txt` | 68 | 68 | 0 | PASS |  |

## Line-by-line totals by kind

| Kind | Files | Bytes | Lines | Trail ws lines | Non-ASCII lines | Zero-width lines | Max line | Files with issues | Files with warnings |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `gitignore` | 1 | 207 | 14 | 0 | 0 | 0 | 63 | 0 | 0 |
| `js` | 26 | 142,605 | 3,223 | 0 | 15 | 0 | 240 | 0 | 0 |
| `json` | 58 | 961,454 | 65,412 | 0 | 78 | 0 | 427 | 0 | 0 |
| `jsonl` | 2 | 18,990 | 51 | 0 | 0 | 0 | 552 | 0 | 0 |
| `log` | 5 | 4,628 | 33 | 0 | 0 | 0 | 310 | 0 | 2 |
| `md` | 64 | 242,666 | 2,990 | 0 | 197 | 0 | 674 | 0 | 0 |
| `py` | 13 | 142,381 | 3,302 | 0 | 0 | 0 | 318 | 0 | 1 |
| `txt` | 7 | 63,074 | 971 | 0 | 0 | 0 | 143 | 0 | 0 |
| `yml` | 1 | 2,422 | 70 | 0 | 0 | 0 | 164 | 0 | 0 |

## Line-by-line file audit

Every file present at audit time is listed with its size, line count, line-ending style, encoding,
line metrics (tabs, trailing whitespace, max line length), per-line NUL/control-character checks,
parser/syntax result, flags, full SHA-256 digest and manifest accounting coverage.

| File | Kind | Bytes | Lines | Endings | Enc | Tabs | Trail ws | Max len | Status | Covered by | SHA-256 | Flags |
|---|---|---:|---:|---|---|---:|---:|---:|---|---|---|---|
| `.github/workflows/ci.yml` | yml | 2,422 | 70 | lf | utf-8 | 0 | 0 | 164 | ok | integration | 0c44057b347abafb623e4492972108cc746a503ef62c4994cd86d0457a38c95c |  |
| `.gitignore` | gitignore | 207 | 14 | lf | utf-8 | 0 | 0 | 63 | ok | integration | 03b4c04ccd4ac1a40a06b1046c677fe391df1b4d2207539d9475b474b9837b0c |  |
| `CHANGELOG.md` | md | 8,881 | 181 | lf | utf-8 | 0 | 0 | 125 | ok | integration | 97395d60380891338e8d5e53562e9c2ff1f979b84c73d01750d77672c43e4208 |  |
| `COPYRIGHT` | txt | 1,403 | 29 | lf | utf-8 | 0 | 0 | 74 | ok | integration | a823a696008a2ed9bf88d9d243b6a3eaa4a3afe5c494428e7011e7fb56203e79 |  |
| `LICENSE` | txt | 35,149 | 674 | lf | utf-8 | 0 | 0 | 78 | ok | integration | 3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986 |  |
| `NEURAL_UPGRADE.md` | md | 3,036 | 44 | lf | utf-8 | 0 | 0 | 128 | ok | sidecar-root | d3c907ffa31f226d9ea46b2d1bc78128ed8f80e97de5f6835065aa1cb8e94e17 |  |
| `NOTICE` | txt | 1,245 | 26 | lf | utf-8 | 0 | 0 | 84 | ok | integration | e00918288946fbd22881f747d7a2fd8ec3dd019cc7f6babb9cb32090dd357d00 |  |
| `README.md` | md | 3,056 | 40 | lf | utf-8 | 0 | 0 | 361 | ok | original | c2bdf220bfdfc797be388aff8cdb19de9c4eaba240f501fde7e11e042ca45f0d |  |
| `README_RELEASE.md` | md | 3,267 | 43 | lf | utf-8 | 0 | 0 | 328 | ok | integration | c613f96881fa6b24c539ee09d442f88293a5b8063037de06a71fbf3e40f33b96 |  |
| `SHA256SUMS.txt` | txt | 7,662 | 87 | lf | utf-8 | 0 | 0 | 102 | ok | manifest-root | 02dfe02339077e6c1573fc5a44ff183246bb4d162c13b822ca19e09d0392bd2f |  |
| `SHA256SUMS_NEURAL_UPGRADE.txt` | txt | 9,159 | 70 | lf | utf-8 | 0 | 0 | 143 | ok | manifest-root | b0b8ae751b4f0c287ab7fd48cb67b98a57544b697ed01d73007c2fadf472e168 |  |
| `SHA256SUMS_REPO_INTEGRATION.txt` | txt | 1,540 | 17 | lf | utf-8 | 0 | 0 | 108 | ok | manifest-root | 5d3fd9e85c8dfc6f37d8cece683a30c7c4e5b69a3250ccb662d2ef7b8129cd35 |  |
| `artifacts_digest.json` | json | 6,827 | 223 | lf | utf-8 | 0 | 0 | 88 | ok | original | f415fc7342ea78f8260cb08a3534adaaefa4248fd673ef0ec972314eb941b40c |  |
| `build-receipt.json` | json | 2,701 | 98 | lf | utf-8 | 0 | 0 | 124 | ok | original | 571cbb4459c9068d8d9e1b90d7957b17d2e8149ebf0c814beaab09a83799b8c6 |  |
| `component-run.json` | json | 1,983 | 71 | lf | utf-8 | 0 | 0 | 109 | ok | original | ee358df07057de2b18c9a4452fe799fed539f53699ae6ab99fb7db50806bdf41 |  |
| `config.json` | json | 2,353 | 83 | lf | utf-8 | 0 | 0 | 275 | ok | original | 6ae0a5e5c9dfaf088677133dd3d2049ec09629f5abad9c01c662dc7230c9064e |  |
| `contract/boundary.schema.json` | json | 1,310 | 59 | lf | utf-8 | 0 | 0 | 182 | ok | original | a79d4f6041a961eaef5b574c93ab9116003f2d766a9a775d4854affccb37c3b5 |  |
| `contract/errors.json` | json | 643 | 18 | lf | utf-8 | 0 | 0 | 104 | ok | original | b3f212329dc7af12bb4ab536343474618369b9932958f1e40c67e6520eec3839 |  |
| `decisions.md` | md | 1,945 | 12 | lf | utf-8 | 0 | 0 | 261 | ok | original | 4ff260ed03d6e040bda17cb83aa94a11c50957e52fd29a52f3a38df2cb095a23 |  |
| `dossier/README.md` | md | 3,056 | 40 | lf | utf-8 | 0 | 0 | 361 | ok | original | c2bdf220bfdfc797be388aff8cdb19de9c4eaba240f501fde7e11e042ca45f0d |  |
| `dossier/b08_core.json` | json | 704 | 21 | lf | utf-8 | 0 | 0 | 109 | ok | original | ea3e5659712c7404b4471d9f0a1cd6beeeefa1acc26bca589d892f1c3285d383 |  |
| `dossier/component-run.json` | json | 1,983 | 71 | lf | utf-8 | 0 | 0 | 109 | ok | original | 2e02721aa9da5280f3de0087a0c417d58462d97641d6269133f0998396922a16 |  |
| `dossier/config.json` | json | 2,353 | 83 | lf | utf-8 | 0 | 0 | 275 | ok | original | 6ae0a5e5c9dfaf088677133dd3d2049ec09629f5abad9c01c662dc7230c9064e |  |
| `dossier/decisions.md` | md | 1,945 | 12 | lf | utf-8 | 0 | 0 | 261 | ok | original | 4ff260ed03d6e040bda17cb83aa94a11c50957e52fd29a52f3a38df2cb095a23 |  |
| `dossier/failure-cards.md` | md | 1,480 | 24 | lf | utf-8 | 0 | 0 | 153 | ok | original | 0fd2105ae01a10127c1aefccbbc1fa497810713cf1589ddca5ab1311f9c5bddb |  |
| `dossier/ff_triage.md` | md | 2,720 | 41 | lf | utf-8 | 0 | 0 | 218 | ok | original | 752071c4fdeac728d5237f94c8419730107446717816e22a5b686b3498767d82 |  |
| `dossier/handoff.md` | md | 1,357 | 18 | lf | utf-8 | 0 | 0 | 319 | ok | original | 8feb73bd55e2b6a782cc263704c70b2f7f02bd5532275c53c9d9d4309e7e8a12 |  |
| `dossier/hardening.md` | md | 1,579 | 15 | lf | utf-8 | 0 | 0 | 190 | ok | original | d538d6bb7405a7ec49fd8523eb78a276ba2d985885f98cd58e4f17a4450a9ff7 |  |
| `dossier/limitations.md` | md | 1,758 | 21 | lf | utf-8 | 0 | 0 | 204 | ok | original | 7ccc8342d3f6b9bfe899e76d0106fc0700932dda38a9fdefbc3a9624c5b8ef03 |  |
| `dossier/mechanism-design.md` | md | 1,906 | 34 | lf | utf-8 | 0 | 0 | 298 | ok | original | 28f5bad36b905c0ddb402b16306623aecdb6e3ef4b94e6238b6b733e80a32fe8 |  |
| `dossier/next-iteration-plan.md` | md | 1,470 | 15 | lf | utf-8 | 0 | 0 | 240 | ok | original | 8bb1d0f0bfb05cf86b5f6c132a3cd1dacd41a07c0426bcc92c428462aed63ac6 |  |
| `dossier/phase_0.json` | json | 2,829 | 61 | lf | utf-8 | 0 | 0 | 427 | ok | original | 63e944d2c6a625e9533b5a0c89dee9058edfad9ed867399f81e5add186c46922 |  |
| `dossier/phase_0_report.md` | md | 1,947 | 42 | lf | utf-8 | 0 | 0 | 417 | ok | original | 940cd95e3db7fa3b2137f64015c0f62265639f97065943151f66a6c8f62369c8 |  |
| `dossier/phase_1.json` | json | 2,574 | 55 | lf | utf-8 | 0 | 0 | 295 | ok | original | 45244acb863ab7e2935bba3f30f9535290a889ea0958e58d39921787ff4c138b |  |
| `dossier/phase_1_report.md` | md | 1,850 | 42 | lf | utf-8 | 0 | 0 | 285 | ok | original | 4f866f143fdf5689ef400c585220c9b1a2e14665d87a81d1ea0c601e30d37465 |  |
| `dossier/phase_2.json` | json | 2,627 | 55 | lf | utf-8 | 0 | 0 | 427 | ok | original | e4123a3c84b6aeb3011ccbd869997bb165c031b725f4409c2b7d223cd508d60d |  |
| `dossier/phase_2_report.md` | md | 1,917 | 42 | lf | utf-8 | 0 | 0 | 417 | ok | original | e2f06439de028effa4259edef4327b103315f6600d9b9a1edbf2431ae3c21c35 |  |
| `dossier/phase_3.json` | json | 2,439 | 55 | lf | utf-8 | 0 | 0 | 295 | ok | original | 2ff597cdff4cd4048242a63535defb626cbdc54e09c324d43a89996184f63b56 |  |
| `dossier/phase_3_report.md` | md | 1,798 | 42 | lf | utf-8 | 0 | 0 | 285 | ok | original | 49cb43976b5d47bab918a4ffe957a6a9bb0c882681f17d92e10b9ee772821cda |  |
| `dossier/phase_4.json` | json | 2,675 | 55 | lf | utf-8 | 0 | 0 | 427 | ok | original | da8d2d9d6dc6d692b647a52b402625cb27f5899ee1fa62363ba08a053e4593ec |  |
| `dossier/phase_4_report.md` | md | 1,926 | 42 | lf | utf-8 | 0 | 0 | 417 | ok | original | 045344facd42304f8ffb634a647d380fad603fcf2fb5053cad52a1be715b73eb |  |
| `dossier/phase_5.json` | json | 2,230 | 57 | lf | utf-8 | 0 | 0 | 156 | ok | original | 26bd0d73e9f05ed8e9787b84f19e11bf30fc3f46660f74249fbde181e534c77b |  |
| `dossier/phase_5_report.md` | md | 1,681 | 42 | lf | utf-8 | 0 | 0 | 186 | ok | original | 4d31448dea08f4d8768ebd0319f499dbed80b2298df1b3d6856e2b79e5e7cc0e |  |
| `dossier/replay.json` | json | 817 | 30 | lf | utf-8 | 0 | 0 | 113 | ok | original | 6d91c92804ac0f345e4c1bd85f1188777109c7c4ac62c95fd1aeb8a2261050cd |  |
| `dossier/replay_baseline.json` | json | 3,830 | 83 | lf | utf-8 | 0 | 0 | 184 | ok | original | 42dc1ee2acfda74c13172ea938dd3264497e7cbeafbe0c052cb66676505a5bfb |  |
| `dossier/report.json` | json | 5,152 | 188 | lf | utf-8 | 0 | 0 | 318 | ok | original | 11edafcb912d220044733f239b15608ad2155d10585c8f9a762dc59a510abf80 |  |
| `dossier/results.md` | md | 4,550 | 45 | lf | utf-8 | 0 | 0 | 490 | ok | original | 6e43b41d5116862a9f1cfaa952736f46101f483323c0ef57f44d464461356430 |  |
| `dossier/resume.md` | md | 809 | 17 | lf | utf-8 | 0 | 0 | 194 | ok | original | 2a06f97be0d4f92897f025f84413a3479702e97be442f92359cd9c3b619b2e1e |  |
| `dossier/rollback-register.md` | md | 845 | 9 | lf | utf-8 | 0 | 0 | 238 | ok | original | 57c13fe48d76b6d0277551185d4e801cabd23cab47cbfe40d71ffa6cb68ded20 |  |
| `dossier/spec-scope.md` | md | 3,884 | 43 | lf | utf-8 | 0 | 0 | 382 | ok | original | 0498ee71936e03477a33c9232df6a45e9b07103716781b781104112cd56d689d |  |
| `dossier/task-evidence.md` | md | 20,080 | 120 | lf | utf-8 | 0 | 0 | 308 | ok | original | df52f6dff4df3b3ad9e6a23d7939fb096b3efe0df252930a3bf6b0b3b8decbb6 |  |
| `dossier/threat-model.md` | md | 1,960 | 14 | lf | utf-8 | 0 | 0 | 264 | ok | original | 8047a3c2f8c9b1759ba0be1b98fb518dda4b8d12037005bc5676a2a1a358d719 |  |
| `failure-cards.md` | md | 1,480 | 24 | lf | utf-8 | 0 | 0 | 153 | ok | original | 0fd2105ae01a10127c1aefccbbc1fa497810713cf1589ddca5ab1311f9c5bddb |  |
| `ff_triage.md` | md | 2,720 | 41 | lf | utf-8 | 0 | 0 | 218 | ok | original | 752071c4fdeac728d5237f94c8419730107446717816e22a5b686b3498767d82 |  |
| `fixtures/expected.jsonl` | jsonl | 6,452 | 20 | lf | utf-8 | 0 | 0 | 322 | ok | original | a0fcda2dc1df9d514c37a0e52053721ea772739700d70b6084f599b717ddad00 |  |
| `handoff.md` | md | 1,357 | 18 | lf | utf-8 | 0 | 0 | 319 | ok | original | 8feb73bd55e2b6a782cc263704c70b2f7f02bd5532275c53c9d9d4309e7e8a12 |  |
| `hardening.md` | md | 1,579 | 15 | lf | utf-8 | 0 | 0 | 190 | ok | original | d538d6bb7405a7ec49fd8523eb78a276ba2d985885f98cd58e4f17a4450a9ff7 |  |
| `limitations.md` | md | 1,758 | 21 | lf | utf-8 | 0 | 0 | 204 | ok | original | 7ccc8342d3f6b9bfe899e76d0106fc0700932dda38a9fdefbc3a9624c5b8ef03 |  |
| `logs/preflight.log` | log | 1,025 | 8 | crlf | utf-8 | 0 | 0 | 310 | ok | original | 394c07ee1bd24d21d530da7bbdbd600e0b986166db8dd4a51e9eafd5932964f3 |  |
| `logs/pytest.log` | log | 302 | 3 | crlf | utf-8 | 0 | 0 | 199 | ok | original | 4a7edf796cac1c52fb4b08d5041389ca56f5ec6f5c9a5ce621c87d13777228ef |  |
| `logs/replay.log` | log | 1,707 | 10 | mixed | utf-8 | 0 | 0 | 271 | warning | original | 4a95e550db93e07223985fdafce81d10c77aaaba6bf8a613e2bfeaec298dc04e | mixed line endings (CRLF/LF/CR) |
| `logs/reports.log` | log | 791 | 7 | mixed | utf-8 | 0 | 0 | 199 | warning | original | eef88f061c788f6fbd534d2f3c31cbf8855e3c8abbd76135d25207388ab13970 | mixed line endings (CRLF/LF/CR) |
| `logs/run.log` | log | 803 | 5 | crlf | utf-8 | 0 | 0 | 270 | ok | original | 4fcddd48da1945d6011607fc5b922d9aa2c682fa50fb00f19f6634f5f39d2042 |  |
| `mechanism-design.md` | md | 1,906 | 34 | lf | utf-8 | 0 | 0 | 298 | ok | original | 28f5bad36b905c0ddb402b16306623aecdb6e3ef4b94e6238b6b733e80a32fe8 |  |
| `neural_research_kits/INTEGRATION_MATRIX.md` | md | 5,261 | 31 | lf | utf-8 | 0 | 0 | 346 | ok | integration | a2674991536cf45051216d1c05c988d4d07cc55648c61e7650fee65fed458fdb |  |
| `neural_research_kits/PROVENANCE.md` | md | 9,742 | 152 | lf | utf-8 | 0 | 0 | 172 | ok | integration | 27aee4408f081f685d21651a0794b8177f9e1a74ebf56f2f45311ce706e3a07c |  |
| `neural_research_kits/README.md` | md | 7,101 | 145 | lf | utf-8 | 0 | 0 | 147 | ok | integration | 84b18d3fc147829c0c105e723e625d5190b0cee8753149d4935e37808ac42319 |  |
| `neural_research_kits/__init__.py` | py | 1,782 | 58 | lf | utf-8 | 0 | 0 | 85 | ok | integration | 91963a62ce8448a8cea3cd82cd917161b972d2269d0cfb077c6de056165a7c60 |  |
| `neural_research_kits/__main__.py` | py | 5,657 | 140 | lf | utf-8 | 0 | 0 | 109 | ok | integration | c2b0c64571d1b3ad2929314f69a954de2ba7bdab5ea492f639dbeb9a198329bc |  |
| `neural_research_kits/affine.py` | py | 11,705 | 329 | lf | utf-8 | 0 | 0 | 98 | ok | integration | 51e5bd7d9c99582b87bfb75df0d1bcc71c6d1017ab792629a60b8e038baa53dc |  |
| `neural_research_kits/audit.py` | py | 40,466 | 842 | lf | utf-8 | 0 | 0 | 318 | ok | integration | 99c2bcd4fe772676329e6acb38e2ad028f308176b968cae688c8e78f05285f33 |  |
| `neural_research_kits/bindings.py` | py | 7,527 | 176 | lf | utf-8 | 0 | 0 | 116 | ok | integration | a0e3470a6bc3d067eded62cf0d044416e0bc52518c3058bec598f3a4db4aefd5 |  |
| `neural_research_kits/runner.py` | py | 20,341 | 466 | lf | utf-8 | 0 | 0 | 105 | ok | integration | 5ee8fbfcc56c6d6dd359bebc5de7987b24f03a16560770d0feece4c92aea5d2a |  |
| `next-iteration-plan.md` | md | 1,470 | 15 | lf | utf-8 | 0 | 0 | 240 | ok | original | 8bb1d0f0bfb05cf86b5f6c132a3cd1dacd41a07c0426bcc92c428462aed63ac6 |  |
| `preflight/report.json` | json | 5,152 | 188 | lf | utf-8 | 0 | 0 | 318 | ok | original | 11edafcb912d220044733f239b15608ad2155d10585c8f9a762dc59a510abf80 |  |
| `qualification/b08_core.json` | json | 704 | 21 | lf | utf-8 | 0 | 0 | 109 | ok | original | ea3e5659712c7404b4471d9f0a1cd6beeeefa1acc26bca589d892f1c3285d383 |  |
| `registry/anchors.json` | json | 32,660 | 1077 | lf | utf-8 | 0 | 0 | 130 | ok | original | 4aff06ec41c7a06d843ed0f57d4f6b07cf453a944e4cff77291836a272e70ec4 |  |
| `registry/source-register.md` | md | 7,029 | 44 | lf | utf-8 | 0 | 0 | 269 | ok | original | cb8bae716f46162a8b87305072c0872ef6f5ebb60d0679463666dbcf5828b575 |  |
| `registry/sources.jsonl` | jsonl | 12,538 | 31 | lf | utf-8 | 0 | 0 | 552 | ok | original | 59d47657a4cf27f06b05f6435b4c3a37f6b8e526433c9961948ce7d25bd563a5 |  |
| `results.md` | md | 4,550 | 45 | lf | utf-8 | 0 | 0 | 490 | ok | original | 6e43b41d5116862a9f1cfaa952736f46101f483323c0ef57f44d464461356430 |  |
| `resume.md` | md | 809 | 17 | lf | utf-8 | 0 | 0 | 194 | ok | original | 2a06f97be0d4f92897f025f84413a3479702e97be442f92359cd9c3b619b2e1e |  |
| `rollback-register.md` | md | 845 | 9 | lf | utf-8 | 0 | 0 | 238 | ok | original | 57c13fe48d76b6d0277551185d4e801cabd23cab47cbfe40d71ffa6cb68ded20 |  |
| `spec-scope.md` | md | 3,884 | 43 | lf | utf-8 | 0 | 0 | 382 | ok | original | 0498ee71936e03477a33c9232df6a45e9b07103716781b781104112cd56d689d |  |
| `src/preflight_b08.py` | py | 385 | 10 | lf | utf-8 | 0 | 0 | 91 | ok | original | 0b5f38f825145aab58cc676ab45d2db41cdf0547e03ea7b9818e9b4e69a948e2 |  |
| `src/replay_b08.py` | py | 557 | 13 | lf | utf-8 | 0 | 0 | 91 | ok | original | 632493a9d9c2285d014b0eb8cff2196e8d9295b17e84a376ba562a35f74490a8 |  |
| `src/run_b08.py` | py | 399 | 10 | lf | utf-8 | 0 | 0 | 102 | ok | original | 17d055d94d7bd85bc3f233804cc9b92be55a0b7c7ccfff9fd16b37a91e338dbb |  |
| `src/write_reports_b08.py` | py | 380 | 10 | lf | utf-8 | 0 | 0 | 90 | ok | original | a88bd557cbd533232743dbd0cccad2342702f04a51ac4082bd7f4d8245f60011 |  |
| `task-evidence.md` | md | 20,080 | 120 | lf | utf-8 | 0 | 0 | 308 | ok | original | df52f6dff4df3b3ad9e6a23d7939fb096b3efe0df252930a3bf6b0b3b8decbb6 |  |
| `tests/test_b08.py` | py | 5,232 | 130 | lf | utf-8 | 0 | 0 | 149 | ok | original | 7708afdae5977ce4a603afcd4f79b52e91cf1c4c02accfd9b8f4eed562b50fcd |  |
| `tests/test_neural_kits.py` | py | 19,954 | 502 | lf | utf-8 | 0 | 0 | 106 | ok | integration | 2e9f515fa03bfeea07b097cc4f2e7a7965c6b461470bf8884fcf28283a352a05 |  |
| `threat-model.md` | md | 1,960 | 14 | lf | utf-8 | 0 | 0 | 264 | ok | original | 8047a3c2f8c9b1759ba0be1b98fb518dda4b8d12037005bc5676a2a1a358d719 |  |
| `upgrades/neural_research_kits/ABILITY_REPORT.md` | md | 6,290 | 60 | lf | utf-8 | 0 | 0 | 322 | ok | sidecar-root, sidecar-inner | 97f1e81218af97f90c43b51631eab0bd6fcc0609202cbdc5668b6bc819319687 |  |
| `upgrades/neural_research_kits/PERFORMANCE_REPORT.md` | md | 1,227 | 21 | lf | utf-8 | 0 | 0 | 97 | ok | sidecar-root, sidecar-inner | 896c69362d7f2d5181fa9c710918e5ab9c66434409ea067f8e617002c1099e3a |  |
| `upgrades/neural_research_kits/README.md` | md | 3,001 | 57 | lf | utf-8 | 0 | 0 | 94 | ok | sidecar-root, sidecar-inner | 83ab55b3ba9d8f6bc7bbd1ec0843fac9b2becde5dffb7a583641b7787ba370c3 |  |
| `upgrades/neural_research_kits/SHA256SUMS_UPGRADE.txt` | txt | 6,916 | 68 | lf | utf-8 | 0 | 0 | 113 | ok | sidecar-root | a07f4581996933898ff4b5ae23d510befff0ffb092dfa90041cef87d6f49f6fd |  |
| `upgrades/neural_research_kits/apply_kits.js` | js | 22,693 | 605 | lf | utf-8 | 0 | 0 | 114 | ok | sidecar-root, sidecar-inner | ff64da4aaaa4dbb44a6e0ca97c85b63fe70e5759991d39a58069e5ed0afe4817 |  |
| `upgrades/neural_research_kits/apply_kits.py` | py | 27,996 | 616 | lf | utf-8 | 0 | 0 | 198 | warning | sidecar-root, sidecar-inner | 3449fcfa49fda5973d87da2930275852a48cc5be75622eb47ea5dea618a91428 | line 176: use of exec() |
| `upgrades/neural_research_kits/kit_application.json` | json | 12,195 | 527 | lf | utf-8 | 0 | 0 | 100 | ok | sidecar-root, sidecar-inner | 896dc144a31a271fc9ac8396661596ecd43308d897cfa0b112a0c4f20484292b |  |
| `upgrades/neural_research_kits/performance_report.json` | json | 1,205 | 42 | lf | utf-8 | 0 | 0 | 95 | ok | sidecar-root, sidecar-inner | 5f31ec8a2a8f42f63c6a36f75a117fd76579e3adc9f596e36043ba831c03fe76 |  |
| `upgrades/neural_research_kits/upgrade_results.json` | json | 11,885 | 512 | lf | utf-8 | 0 | 0 | 114 | ok | sidecar-root, sidecar-inner | 20813cd7dca2b1e72223755d6f195770a7e0a1d059f0abcafe7481fe6c7238b2 |  |
| `upgrades/neural_research_kits/vendor/K01_Formula_Neural/README.md` | md | 4,184 | 46 | lf | utf-8 | 0 | 0 | 583 | ok | sidecar-root, sidecar-inner | a2a94305a87620d59bf2671728af88b08c31fd07b818100f896d54c691d361eb |  |
| `upgrades/neural_research_kits/vendor/K01_Formula_Neural/network.js` | js | 12,495 | 279 | crlf | utf-8 | 0 | 0 | 197 | ok | sidecar-root, sidecar-inner | 7ba5d9120d5df516d82913daaef0bc467e89160d2f8a58c8252526331b033b97 |  |
| `upgrades/neural_research_kits/vendor/K02_Sentence_Network/README.md` | md | 3,878 | 45 | lf | utf-8 | 0 | 0 | 435 | ok | sidecar-root, sidecar-inner | 9893dad4b80a8752efd581a04ac7a1b3903d639fc76169821680183babc80395 |  |
| `upgrades/neural_research_kits/vendor/K02_Sentence_Network/fabric.js` | js | 10,672 | 207 | crlf | utf-8 | 0 | 0 | 240 | ok | sidecar-root, sidecar-inner | f4571ddc79fa6507a6ab65946872573568583b0dce2a0e35e87d1ebad97fbd10 |  |
| `upgrades/neural_research_kits/vendor/K03_Event_Memory/README.md` | md | 6,604 | 74 | lf | utf-8 | 0 | 0 | 584 | ok | sidecar-root, sidecar-inner | 1df988af1ea0d3d772d631ceef511588a539fe506d731a0f89988afd6e60941e |  |
| `upgrades/neural_research_kits/vendor/K03_Event_Memory/circuits.json` | json | 27,051 | 1976 | lf | utf-8 | 0 | 0 | 25 | ok | sidecar-root, sidecar-inner | d32fd7ecb505295ca83e92e321f95325daa1c27aa81dd5b7b2ba0344b5fc50d8 |  |
| `upgrades/neural_research_kits/vendor/K03_Event_Memory/events.js` | js | 7,174 | 150 | lf | utf-8 | 0 | 0 | 136 | ok | sidecar-root, sidecar-inner | 878cc77e429cf37d877c465f3f468612e1ca410870a0a18fe6174117d14b7b22 |  |
| `upgrades/neural_research_kits/vendor/K03_Event_Memory/world.js` | js | 2,324 | 47 | lf | utf-8 | 0 | 0 | 140 | ok | sidecar-root, sidecar-inner | fb60f99ef3f37f77e8550629b1486544573bf3bacfba94fef753533b0b555646 |  |
| `upgrades/neural_research_kits/vendor/K04_Neural_Memory_Discovery/README.md` | md | 5,039 | 53 | lf | utf-8 | 0 | 0 | 515 | ok | sidecar-root, sidecar-inner | fdfb1eab305130a5b402c2534e1d7dd72d939400e15e311138e19a793b60f995 |  |
| `upgrades/neural_research_kits/vendor/K04_Neural_Memory_Discovery/answers.js` | js | 915 | 24 | lf | utf-8 | 0 | 0 | 102 | ok | sidecar-root, sidecar-inner | 879b51eacc3883042b38c29120125de781a1444e32019efd952231e792b1b093 |  |
| `upgrades/neural_research_kits/vendor/K04_Neural_Memory_Discovery/compile.js` | js | 5,426 | 130 | lf | utf-8 | 0 | 0 | 109 | ok | sidecar-root, sidecar-inner | c409bae5fd934373a7ec5ff6d6ed00fe401f2747d86af3c22cd87dae19f0a189 |  |
| `upgrades/neural_research_kits/vendor/K04_Neural_Memory_Discovery/graphs.json` | json | 231,392 | 16838 | lf | utf-8 | 0 | 0 | 25 | ok | sidecar-root, sidecar-inner | 32f295aab0e8998ecf419eae37ff0cf214b31259fc6d67ea8355fc2801b778ab |  |
| `upgrades/neural_research_kits/vendor/K04_Neural_Memory_Discovery/learn.js` | js | 3,425 | 89 | lf | utf-8 | 0 | 0 | 91 | ok | sidecar-root, sidecar-inner | c1b27991060746780bde7b081462a422f2a5303ef3965ad64990a866817c3b4c |  |
| `upgrades/neural_research_kits/vendor/K05_Neural_Memory/README.md` | md | 5,889 | 56 | lf | utf-8 | 0 | 0 | 674 | ok | sidecar-root, sidecar-inner | 417d9f958016568641adf6c0312ec2ec2357063def3808b660e66b2410feb1ff |  |
| `upgrades/neural_research_kits/vendor/K05_Neural_Memory/network.js` | js | 11,873 | 271 | crlf | utf-8 | 0 | 0 | 169 | ok | sidecar-root, sidecar-inner | 4cd3b92b2ccb2978c38d6043a3625d6c727aa6ced712820f1a4153dac672a2a5 |  |
| `upgrades/neural_research_kits/vendor/K05_Neural_Memory/results.json` | json | 5,717 | 334 | lf | utf-8 | 0 | 0 | 37 | ok | sidecar-root, sidecar-inner | ce87fb5cd17a0b6fe389cf336b4e14ad639784019c953e9f1086888827131261 |  |
| `upgrades/neural_research_kits/vendor/K06_Question_Circuit/README.md` | md | 5,918 | 58 | lf | utf-8 | 0 | 0 | 464 | ok | sidecar-root, sidecar-inner | 659a76cba5dd66eea9cf9cc9e1f1d7fba3e5665f641dd499d57c8d1bea27ba1e |  |
| `upgrades/neural_research_kits/vendor/K06_Question_Circuit/compile.js` | js | 5,426 | 130 | lf | utf-8 | 0 | 0 | 109 | ok | sidecar-root, sidecar-inner | c409bae5fd934373a7ec5ff6d6ed00fe401f2747d86af3c22cd87dae19f0a189 |  |
| `upgrades/neural_research_kits/vendor/K06_Question_Circuit/model.json` | json | 83,782 | 6734 | lf | utf-8 | 0 | 0 | 25 | ok | sidecar-root, sidecar-inner | 4c9f33c83bd7dcad097bfe9f8119bef100781fd7022626b07c30bbcd375eeed6 |  |
| `upgrades/neural_research_kits/vendor/K06_Question_Circuit/network.js` | js | 2,371 | 45 | lf | utf-8 | 0 | 0 | 101 | ok | sidecar-root, sidecar-inner | 66291c060eaaf3328e2ad5ee77f9b5f4f635122cf2a283881afe38b3bdbe32fc |  |
| `upgrades/neural_research_kits/vendor/K06_Question_Circuit/reader.js` | js | 5,015 | 104 | lf | utf-8 | 0 | 0 | 191 | ok | sidecar-root, sidecar-inner | 10189c621f6952544e0ca4214c60dba4deae80102c53ac9635c32cff5734c6b0 |  |
| `upgrades/neural_research_kits/vendor/K06_Question_Circuit/scenes.json` | json | 1,411 | 114 | lf | utf-8 | 0 | 0 | 13 | ok | sidecar-root, sidecar-inner | 0298e454494e6fc7ffa460fddb663d92dd2b8b9cd761763636f2145b6f235424 |  |
| `upgrades/neural_research_kits/vendor/K06_Question_Circuit/test-questions.json` | json | 40,889 | 2972 | lf | utf-8 | 0 | 0 | 73 | ok | sidecar-root, sidecar-inner | 8bd8f9ee3aba84f928ce0d09034a6df4797470b074a954f15a824662505b0111 |  |
| `upgrades/neural_research_kits/vendor/K07_Neural_Action/README.md` | md | 5,687 | 50 | lf | utf-8 | 0 | 0 | 431 | ok | sidecar-root, sidecar-inner | 7836fb9b3c5cfb1fc2fc851c1b93f976fcee08286d42518071b2dd0e030281a1 |  |
| `upgrades/neural_research_kits/vendor/K07_Neural_Action/action-model.json` | json | 8,095 | 857 | lf | utf-8 | 0 | 0 | 25 | ok | sidecar-root, sidecar-inner | e9812082ac21faa26a75137934154e9477e70750dfb3a13452689bc234d6a849 |  |
| `upgrades/neural_research_kits/vendor/K07_Neural_Action/actions.js` | js | 5,913 | 124 | lf | utf-8 | 0 | 0 | 185 | ok | sidecar-root, sidecar-inner | d11696688e09c76976ca0816e68bf3db0df63f9da7b6558b5f6e4aec700d8fab |  |
| `upgrades/neural_research_kits/vendor/K07_Neural_Action/examples.json` | json | 3,908 | 326 | lf | utf-8 | 0 | 0 | 44 | ok | sidecar-root, sidecar-inner | 50179dbd8f2c3ea8fee11fe8266aca25f588005aeff5434aab3ee19e794424f9 |  |
| `upgrades/neural_research_kits/vendor/K07_Neural_Action/teacher.js` | js | 2,388 | 54 | crlf | utf-8 | 0 | 0 | 127 | ok | sidecar-root, sidecar-inner | 62ab7293901db710b782793bd4f98aa22d1f496d92bb12bf4943c895951f684f |  |
| `upgrades/neural_research_kits/vendor/K08_Neural_Connection/README.md` | md | 6,173 | 49 | lf | utf-8 | 0 | 0 | 465 | ok | sidecar-root, sidecar-inner | 6d3d95a6844293fb6ee1d5e0833e47d6e313553ed5b19a3e43e08c786cca8d81 |  |
| `upgrades/neural_research_kits/vendor/K08_Neural_Connection/discover.js` | js | 5,043 | 116 | crlf | utf-8 | 0 | 0 | 115 | ok | sidecar-root, sidecar-inner | 31706d5747c827ac593ac9b4f5f7a2213a09b39b6f6c934c0402d505cfe585b3 |  |
| `upgrades/neural_research_kits/vendor/K08_Neural_Connection/graph.js` | js | 2,922 | 63 | lf | utf-8 | 0 | 0 | 165 | ok | sidecar-root, sidecar-inner | 2ce5525cdfa47775e2f20d1cc95babea6cf04cdf96e56246b5d5f79fed90ba7a |  |
| `upgrades/neural_research_kits/vendor/K08_Neural_Connection/model.json` | json | 5,352 | 463 | lf | utf-8 | 0 | 0 | 30 | ok | sidecar-root, sidecar-inner | 524ca681b1db3943a0374d75aa698063d2a504ea4d556ce7da9788d7e57e0891 |  |
| `upgrades/neural_research_kits/vendor/K08_Neural_Connection/scenes.js` | js | 1,476 | 26 | crlf | utf-8 | 0 | 0 | 128 | ok | sidecar-root, sidecar-inner | 613d8bd7063c50f12ab4d5af51143a1dc0dbbcceeee74fe54365dc82ebc8eb40 |  |
| `upgrades/neural_research_kits/vendor/K09_Memory_Growth/README.md` | md | 5,369 | 92 | lf | utf-8 | 0 | 0 | 408 | ok | sidecar-root, sidecar-inner | 9c2188a0a505f7f4532407e06a646b8f7346c88816a4fe80d98fd2cc83d5afe0 |  |
| `upgrades/neural_research_kits/vendor/K09_Memory_Growth/discover.js` | js | 5,043 | 116 | crlf | utf-8 | 0 | 0 | 115 | ok | sidecar-root, sidecar-inner | 31706d5747c827ac593ac9b4f5f7a2213a09b39b6f6c934c0402d505cfe585b3 |  |
| `upgrades/neural_research_kits/vendor/K09_Memory_Growth/graph.js` | js | 2,922 | 63 | lf | utf-8 | 0 | 0 | 165 | ok | sidecar-root, sidecar-inner | 2ce5525cdfa47775e2f20d1cc95babea6cf04cdf96e56246b5d5f79fed90ba7a |  |
| `upgrades/neural_research_kits/vendor/K09_Memory_Growth/model.json` | json | 9,490 | 815 | lf | utf-8 | 0 | 0 | 52 | ok | sidecar-root, sidecar-inner | cdbdb8d888011fd6ee306da8be9ffc197994ce1c3ade7bbaeae6ed17de146ef1 |  |
| `upgrades/neural_research_kits/vendor/K09_Memory_Growth/recurrent.js` | js | 5,040 | 104 | crlf | utf-8 | 0 | 0 | 124 | ok | sidecar-root, sidecar-inner | a1a24a1f297e78eb85ce99d87a7ee01cef20e75f7e226bd3f6f72e029488929c |  |
| `upgrades/neural_research_kits/vendor/K09_Memory_Growth/share.js` | js | 2,397 | 60 | lf | utf-8 | 0 | 0 | 112 | ok | sidecar-root, sidecar-inner | 002557e782912e9e844a7c32765c1e20f1345dedc2ef1f82e53d2521bcbda657 |  |
| `upgrades/neural_research_kits/vendor/K09_Memory_Growth/shared.json` | json | 5,889 | 590 | lf | utf-8 | 0 | 0 | 23 | ok | sidecar-root, sidecar-inner | 17d202a658d482422b0c5ea93941f3bf5548bbed527ac3c09ce9cadcf50db680 |  |
| `upgrades/neural_research_kits/vendor/K10_Neural_Variable/README.md` | md | 6,162 | 92 | lf | utf-8 | 0 | 0 | 586 | ok | sidecar-root, sidecar-inner | b2854d02204a27444f22944f146f3fc942bed20b947a6981a52f9dc9802bfadf |  |
| `upgrades/neural_research_kits/vendor/K10_Neural_Variable/clear.json` | json | 11,214 | 1136 | lf | utf-8 | 0 | 0 | 32 | ok | sidecar-root, sidecar-inner | 33b337fce57d146f2d1dbe7aae0502c2ee995cf50a2ded773bca7b3247932331 |  |
| `upgrades/neural_research_kits/vendor/K10_Neural_Variable/moved.json` | json | 8,999 | 911 | lf | utf-8 | 0 | 0 | 32 | ok | sidecar-root, sidecar-inner | 4eac70e0efb33e0e9e31a0cad37df6133fc3bf86acb75e7e29646aa9bb0c6f26 |  |
| `upgrades/neural_research_kits/vendor/K10_Neural_Variable/original.json` | json | 8,847 | 895 | lf | utf-8 | 0 | 0 | 32 | ok | sidecar-root, sidecar-inner | 63f7f5359f36ebbaba01e1c683abae0ae5b205796aa0bfd2d02952cad857fd6d |  |
| `upgrades/neural_research_kits/vendor/K10_Neural_Variable/pair.json` | json | 10,302 | 1043 | lf | utf-8 | 0 | 0 | 32 | ok | sidecar-root, sidecar-inner | 09b271c4eb51f497afdd4cb0f5e9e19bf070da3565cda01104c538eb8992ba2d |  |
| `upgrades/neural_research_kits/vendor/K10_Neural_Variable/rare.json` | json | 23,497 | 2388 | lf | utf-8 | 0 | 0 | 32 | ok | sidecar-root, sidecar-inner | 2dd7b7a490d52ab8c923fc83c8f89266d8103bca9f5f0f425050bb5b4cd40c5a |  |
| `upgrades/neural_research_kits/vendor/K10_Neural_Variable/runtime.js` | js | 1,626 | 33 | crlf | utf-8 | 0 | 0 | 131 | ok | sidecar-root, sidecar-inner | 4b738918fb87424b043a410f08cc6b16f6ffd77a5c4e75e6dd9f96e57f2a58e3 |  |
| `upgrades/neural_research_kits/vendor/K10_Neural_Variable/xor.json` | json | 11,432 | 1159 | lf | utf-8 | 0 | 0 | 32 | ok | sidecar-root, sidecar-inner | 17024f7d4e0d5fa28427edb18e3e5c8a066043734d1eb0b41107c1f96341c4be |  |
| `upgrades/neural_research_kits/vendor/K11_Active_Neural/README.md` | md | 5,683 | 80 | lf | utf-8 | 0 | 0 | 500 | ok | sidecar-root, sidecar-inner | c809a11bb2885aab4da1f94889afb26045af47c1427963791b5e8c8bed3ae034 |  |
| `upgrades/neural_research_kits/vendor/K11_Active_Neural/base-model.json` | json | 5,352 | 463 | lf | utf-8 | 0 | 0 | 30 | ok | sidecar-root, sidecar-inner | 524ca681b1db3943a0374d75aa698063d2a504ea4d556ce7da9788d7e57e0891 |  |
| `upgrades/neural_research_kits/vendor/K11_Active_Neural/expand.js` | js | 3,255 | 73 | crlf | utf-8 | 0 | 0 | 92 | ok | sidecar-root, sidecar-inner | a196cbee74349e83c65e117a68f1a9c291c83fd759a5552c276aae053129d18c |  |
| `upgrades/neural_research_kits/vendor/K11_Active_Neural/learner.js` | js | 4,934 | 109 | crlf | utf-8 | 0 | 0 | 137 | ok | sidecar-root, sidecar-inner | 42f878abb3945b4df7bf158e5b06778dbe53a1d8b2e85a41ef10be63056c3a68 |  |
| `upgrades/neural_research_kits/vendor/K11_Active_Neural/network.js` | js | 4,978 | 103 | lf | utf-8 | 0 | 0 | 132 | ok | sidecar-root, sidecar-inner | c39620de03f992c0b0d31edcfbe7ba61c98e53699d07534448fe8e25656bc9d1 |  |
| `upgrades/neural_research_kits/vendor/K11_Active_Neural/thrice.json` | json | 6,659 | 669 | lf | utf-8 | 0 | 0 | 32 | ok | sidecar-root, sidecar-inner | b409e0cdfeccf94070671fb4cad15d5e0d3b08228972ed09b1a53ee66e1f3abb |  |
| `upgrades/neural_research_kits/vendor/K11_Active_Neural/twice.json` | json | 5,961 | 597 | lf | utf-8 | 0 | 0 | 32 | ok | sidecar-root, sidecar-inner | 598866f1aab0ebf8b9868965e8908036a2c8e40039ad9a571930a6ebf78661c7 |  |
| `upgrades/neural_research_kits/vendor/K12_Ownership_Neural/README.md` | md | 6,209 | 77 | lf | utf-8 | 0 | 0 | 567 | ok | sidecar-root, sidecar-inner | 8ea4e201a82baf93ab974e1b78136808c6c77ad584764a82f9da1174b89f539c |  |
| `upgrades/neural_research_kits/vendor/K12_Ownership_Neural/claim.json` | json | 149,231 | 9798 | lf | utf-8 | 0 | 0 | 27 | ok | sidecar-root, sidecar-inner | 370d11c1951ad9397dad86f83e6b35930eddc07222b9c4b67b99f9494c6e642a |  |
| `upgrades/neural_research_kits/vendor/K12_Ownership_Neural/model.json` | json | 146,875 | 9641 | lf | utf-8 | 0 | 0 | 27 | ok | sidecar-root, sidecar-inner | 445bb2080f249803fc73d0bdb99ebc531e40e7d69c9f0714788038712e147eb6 |  |
| `upgrades/neural_research_kits/vendor/K12_Ownership_Neural/runtime.js` | js | 4,859 | 98 | crlf | utf-8 | 0 | 0 | 144 | ok | sidecar-root, sidecar-inner | 2017d66ae3a56eed0e1e5e279aad6607550a9785ab7422953f9b8af1719259a3 |  |
| `upgrades/neural_research_kits/vendor/vendor_manifest.json` | json | 19,435 | 482 | lf | utf-8 | 0 | 0 | 115 | ok | sidecar-root, sidecar-inner | 031c4067075ec7464202c1eb6b6bb892cb20ad9fb7b3abd71b55bb01305d3ad9 |  |
| `validation/phase_0.json` | json | 2,829 | 61 | lf | utf-8 | 0 | 0 | 427 | ok | original | 63e944d2c6a625e9533b5a0c89dee9058edfad9ed867399f81e5add186c46922 |  |
| `validation/phase_0_report.md` | md | 1,947 | 42 | lf | utf-8 | 0 | 0 | 417 | ok | original | 940cd95e3db7fa3b2137f64015c0f62265639f97065943151f66a6c8f62369c8 |  |
| `validation/phase_1.json` | json | 2,574 | 55 | lf | utf-8 | 0 | 0 | 295 | ok | original | 45244acb863ab7e2935bba3f30f9535290a889ea0958e58d39921787ff4c138b |  |
| `validation/phase_1_report.md` | md | 1,850 | 42 | lf | utf-8 | 0 | 0 | 285 | ok | original | 4f866f143fdf5689ef400c585220c9b1a2e14665d87a81d1ea0c601e30d37465 |  |
| `validation/phase_2.json` | json | 2,627 | 55 | lf | utf-8 | 0 | 0 | 427 | ok | original | e4123a3c84b6aeb3011ccbd869997bb165c031b725f4409c2b7d223cd508d60d |  |
| `validation/phase_2_report.md` | md | 1,917 | 42 | lf | utf-8 | 0 | 0 | 417 | ok | original | e2f06439de028effa4259edef4327b103315f6600d9b9a1edbf2431ae3c21c35 |  |
| `validation/phase_3.json` | json | 2,439 | 55 | lf | utf-8 | 0 | 0 | 295 | ok | original | 2ff597cdff4cd4048242a63535defb626cbdc54e09c324d43a89996184f63b56 |  |
| `validation/phase_3_report.md` | md | 1,798 | 42 | lf | utf-8 | 0 | 0 | 285 | ok | original | 49cb43976b5d47bab918a4ffe957a6a9bb0c882681f17d92e10b9ee772821cda |  |
| `validation/phase_4.json` | json | 2,675 | 55 | lf | utf-8 | 0 | 0 | 427 | ok | original | da8d2d9d6dc6d692b647a52b402625cb27f5899ee1fa62363ba08a053e4593ec |  |
| `validation/phase_4_report.md` | md | 1,926 | 42 | lf | utf-8 | 0 | 0 | 417 | ok | original | 045344facd42304f8ffb634a647d380fad603fcf2fb5053cad52a1be715b73eb |  |
| `validation/phase_5.json` | json | 2,230 | 57 | lf | utf-8 | 0 | 0 | 156 | ok | original | 26bd0d73e9f05ed8e9787b84f19e11bf30fc3f46660f74249fbde181e534c77b |  |
| `validation/phase_5_report.md` | md | 1,681 | 42 | lf | utf-8 | 0 | 0 | 186 | ok | original | 4d31448dea08f4d8768ebd0319f499dbed80b2298df1b3d6856e2b79e5e7cc0e |  |
| `validation/replay.json` | json | 817 | 30 | lf | utf-8 | 0 | 0 | 113 | ok | original | 6d91c92804ac0f345e4c1bd85f1188777109c7c4ac62c95fd1aeb8a2261050cd |  |
| `validation/replay_baseline.json` | json | 3,830 | 83 | lf | utf-8 | 0 | 0 | 184 | ok | original | 42dc1ee2acfda74c13172ea938dd3264497e7cbeafbe0c052cb66676505a5bfb |  |
| `verification/replay/run1/digest.json` | json | 274 | 9 | lf | utf-8 | 0 | 0 | 88 | ok | original | a94c1c4bce9eb6c32d80d73dd0b813134d85b7f923cde0a38b32319eb1c6220a |  |
| `verification/replay/run2/digest.json` | json | 274 | 9 | lf | utf-8 | 0 | 0 | 88 | ok | original | 7d7c0a11c6e473d3539c000b93367161e5405866c40bcfdf3bc52cf63414c69d |  |
| `verification/replay/run3/digest.json` | json | 274 | 9 | lf | utf-8 | 0 | 0 | 88 | ok | original | 8755e4cc394e5157bd4c2169ffe7cc4e1fac3298ddbe1ab957b82c6487addca6 |  |
