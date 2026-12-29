# B08 — Source Register (RG1)

Total sources: 31 (1 spec, 1 atlas, 1 config, 1 qualification probe, 27 paired vault locations, 1 locator policy).

| ID | Classification | Type | Reference | Verification |
|---|---|---|---|---|
| SRC-SPEC-B08 | source-stated | institutional_master_prompt | attachment_extracted/01_Modular_Master_Prompts_001_041/08_Warrant_Gated_MultiAgent_Swarm_Orchestrato | file hash verified against work/specs.json manifest |
| SRC-ATLAS-B08 | source-stated | portfolio_index | attachment_extracted/00_Atlas_and_Index/00_Master_Portfolio_Index_Dependency_Matrix_UMF_8S_001_041.m | verified in v2.0 package manifest |
| SRC-CONFIG-B08 | implementation-choice | versioned_configuration | config.json | hashed in artifacts_digest.json and preflight/report.json |
| SRC-PROBE-B08 | computed-evidence | qualification_probe | qualification/b08_core.json | executed by src/run_*.py and reproduced in 3 cold replay subprocesses (timing-stripped digest) |
| SRC-FF-D00361 | vault-context (archive-reported) | finished_future_programme | D00361 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-FF-D00363 | vault-context (archive-reported) | finished_future_programme | D00363 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-PV-P11943 | vault-context | prompt_workflow_vault_location | P11943 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-FF-D00001 | vault-context (archive-reported) | finished_future_programme | D00001 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-FF-D00134 | vault-context (archive-reported) | finished_future_programme | D00134 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-FF-D00374 | vault-context (archive-reported) | finished_future_programme | D00374 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-PV-P06812 | vault-context | prompt_workflow_vault_location | P06812 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P06811 | vault-context | prompt_workflow_vault_location | P06811 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-FF-D00366 | vault-context (archive-reported) | finished_future_programme | D00366 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-FF-D00121 | vault-context (archive-reported) | finished_future_programme | D00121 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-FF-D00368 | vault-context (archive-reported) | finished_future_programme | D00368 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-FF-D00373 | vault-context (archive-reported) | finished_future_programme | D00373 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-FF-D00378 | vault-context (archive-reported) | finished_future_programme | D00378 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-PV-P06808 | vault-context | prompt_workflow_vault_location | P06808 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P06807 | vault-context | prompt_workflow_vault_location | P06807 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-FF-D00241 | vault-context (archive-reported) | finished_future_programme | D00241 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-FF-D00371 | vault-context (archive-reported) | finished_future_programme | D00371 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-PV-P06824 | vault-context | prompt_workflow_vault_location | P06824 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P01263 | vault-context | prompt_workflow_vault_location | P01263 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P00284 | vault-context | prompt_workflow_vault_location | P00284 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P07951 | vault-context | prompt_workflow_vault_location | P07951 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P03186 | vault-context | prompt_workflow_vault_location | P03186 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P03065 | vault-context | prompt_workflow_vault_location | P03065 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P12412 | vault-context | prompt_workflow_vault_location | P12412 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P04822 | vault-context | prompt_workflow_vault_location | P04822 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P06288 | vault-context | prompt_workflow_vault_location | P06288 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P06856 | vault-context | prompt_workflow_vault_location | P06856 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |

## Locator policy

- Primary-source locators inside vault cards (external URLs/files) are flagged **PRIMARY_SOURCE_UNVERIFIED**; they were not dereferenced in this execution.
- Finished Future archive verdicts are treated as archive-reported context only and are **not** used as build evidence.
- Paired cards are bound by phase in the v2.0 package `phase_crosswalk.csv`; **0 cards are claimed individually satisfied** in this pass.
- v2.0 package counts: {"anchors": 81, "cards": 1129, "cards_finished_future": 144, "cards_prompt_vault": 985, "context": 2, "core": 799, "distinct_locators": 18, "locations": 27, "locations_finished_future": 12, "locations_prompt_vault": 15, "phases": 6, "spine": 247}
