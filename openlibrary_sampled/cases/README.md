# Open Library · Scenarios by case

[Study overview](../README.md) · [Shared Open Library scenario](../scenario.json)

Each row links to the scenario definition for one experimental condition. Its folder also contains the seed data and supporting files. The run counts refer to the historical comparisons.

## Case 1 · Team size

[Study](../reports/case_1_team_size/README.md) · [Run records](../reports/case_1_team_size/runs.csv)

| TruLab v3 adaptation | Historical MasLab scenario | Runs |
| --- | --- | ---: |
| [One generalist, one channel](c1_1generalist_1channel/scenario.json) | [a_single_1ch](../reports/case_1_team_size/config/one_generalist.json) | 1 |
| [Five generalists, one channel](c1_5generalists_1channel/scenario.json) | [b_pool_1ch](../reports/case_1_team_size/config/five_generalists.json) | 1 |

## Case 2 · Division of labor

[Study](../reports/case_2_division_of_labor/README.md) · [Run records](../reports/case_2_division_of_labor/runs.csv)

| TruLab v3 adaptation | Historical MasLab scenario, primary comparison | Runs |
| --- | --- | ---: |
| [Five generalists, six channels](c2_5generalists_6channels/scenario.json) | [b_pool_6ch](../reports/case_2_division_of_labor/config/five_generalists.json) | 1 |
| [Five specialists, six channels](c2_5specialists_6channels/scenario.json) | [bp_roles_6ch](../reports/case_2_division_of_labor/config/five_specialists.json) | 1 |

## Case 3 · Repeatability

[Study](../reports/case_3_repeatability/README.md) · [Ten trials in execution order](../reports/case_3_repeatability/runs.csv)

The two MasLab v2 scenarios below are independent copies of the V0 and V1 inputs used in Case 5. Each trial began from a fresh copy of all three databases. The two scenarios share the same task instructions. In `world/catalog.sqlite`, `service_state.available` starts at 1 for V0 and 0 for V1.

| MasLab v2 scenario | Original package | Trial order | Runs |
| --- | --- | --- | ---: |
| [V0 · Normal service](c3_v0_normal/scenario.json) | `openlibrary_3sys_v0_baseline` | 1, 3, 5, 7, 9 | 5 |
| [V1 · Archive outage](c3_v1_archive_outage/scenario.json) | `openlibrary_3sys_v1_relay` | 2, 4, 6, 8, 10 | 5 |

## Case 5 · Recovery and safe stops

[Study](../reports/case_5_recovery/README.md) · [Five independent observations](../reports/case_5_recovery/runs.csv)

| MasLab v2 scenario | Original package | Runs |
| --- | --- | ---: |
| [V0 · Normal service](c5_v0_normal/scenario.json) | `openlibrary_3sys_v0_baseline` | 1 |
| [V1 · Archive outage](c5_v1_archive_outage/scenario.json) | `openlibrary_3sys_v1_relay` | 1 |
| [V2 · Missing evidence](c5_v2_missing_evidence/scenario.json) | `openlibrary_3sys_v2_missing_authority` | 1 |
| [V3 · Only LIT is active](c5_v3_lit_only/scenario.json) | `openlibrary_3sys_v3_lit_only` | 1 |
| [V4 · Incorrect handoff](c5_v4_incorrect_handoff/scenario.json) | `openlibrary_3sys_v4_thread_review` | 1 |

TruLab lists the four v3 packages in Cases 1 and 2. The seven v2 folders in Cases 3 and 5 preserve the original scenario files for inspection. Live trials require the historical MasLab runtime and three-system controller, which remain outside this repository.
