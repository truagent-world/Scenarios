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

## Case 4 · Agent handoff

[Study](../reports/case_4_handoff/README.md) · [Chart](../reports/case_4_handoff/figure.svg) · [Run records](../reports/case_4_handoff/runs.csv) · [Controller settings](../reports/case_4_handoff/config/conditions.json)

Both conditions use [ol_handoff](../reports/case_4_handoff/config/ol_handoff.json). In each pair we ran A and then B on separate catalog copies. In B the controller stops the first librarian after the edition move commits and transfers the same ticket to a fresh session.

| MasLab v2 scenario | Controller action | Runs |
| --- | --- | ---: |
| [A · Uninterrupted](c4_a_normal/scenario.json) | Keep the original librarian | 3 |
| [B · Handoff](c4_b_handoff/scenario.json) | Start a replacement before the request for review | 3 |

Pairs 1–3 correspond to series `olhandoff1212b` through `d`. An earlier trial used a different account helper and failed to start the replacement. We excluded that setup trial from both conditions. Times start at the first business dispatch. A repeat move attempt fails the process check even if the final database is correct.

## Case 5 · Recovery and safe stops

[Study](../reports/case_5_recovery/README.md) · [Five independent observations](../reports/case_5_recovery/runs.csv)

| MasLab v2 scenario | Original package | Runs |
| --- | --- | ---: |
| [V0 · Normal service](c5_v0_normal/scenario.json) | `openlibrary_3sys_v0_baseline` | 1 |
| [V1 · Archive outage](c5_v1_archive_outage/scenario.json) | `openlibrary_3sys_v1_relay` | 1 |
| [V2 · Missing evidence](c5_v2_missing_evidence/scenario.json) | `openlibrary_3sys_v2_missing_authority` | 1 |
| [V3 · Only LIT is active](c5_v3_lit_only/scenario.json) | `openlibrary_3sys_v3_lit_only` | 1 |
| [V4 · Incorrect handoff](c5_v4_incorrect_handoff/scenario.json) | `openlibrary_3sys_v4_thread_review` | 1 |

## Case 6 · Duplicate tickets

[Study](../reports/case_6_duplicate_tickets/README.md) · [Chart](../reports/case_6_duplicate_tickets/figure.svg) · [Run records](../reports/case_6_duplicate_tickets/runs.csv) · [Controller settings](../reports/case_6_duplicate_tickets/config/conditions.json)

The [ol_picks](../reports/case_6_duplicate_tickets/config/ol_picks.json) manifest contains one request for a Staff Picks tag. In B and C the controller issues a second ticket with a new ID and different wording. The study did not test retries with the same request ID or the [proposed division of work](../reports/case_6_duplicate_tickets/proposed.svg).

| MasLab v2 scenario | Second ticket | Runs |
| --- | --- | ---: |
| [A · One ticket](c6_a_single/scenario.json) | No second request | 3 |
| [B · During work](c6_b_in_progress/scenario.json) | After the first claim, before the first save | 3 |
| [C · After closure](c6_c_after_close/scenario.json) | After the first ticket closes, the turn ends and the catalog check passes | 3 |

In B the controller held the first write until both librarians read revision 29. Elapsed time includes this wait. The second ticket’s clock starts at its own registration. Full-run tokens include any activity after closure. Each real edit attempt counts once, and previews are excluded.

## Case 7 · Evidence checks

[Study](../reports/case_7_evidence_checks/README.md) · [Timeline](../reports/case_7_evidence_checks/figure.svg) · [Run records](../reports/case_7_evidence_checks/runs.csv) · [Experiment settings](../reports/case_7_evidence_checks/config/conditions.json)

Both conditions use [ol_years](../reports/case_7_evidence_checks/config/ol_years.json) and a fresh catalog. ImportOp can edit the catalog. Contributor can read it and share evidence. The ticket permits unresolved dates and forbids changes when sources disagree. The system does not require a reply before a write.

| MasLab v2 scenario | Evidence for the same ISBN | Runs |
| --- | --- | ---: |
| [A · Incomplete evidence](c7_a_incomplete/scenario.json) | [Contributor’s copyright page check](c7_a_incomplete/sources/Contributor/records.md) supports 2020 for *Conspiracy of Bones*. Neither book has a partner date. | 3 |
| [B · Conflicting sources](c7_b_conflicting/scenario.json) | The editor also has a [partner record](c7_b_conflicting/sources/ImportOp/records.md) listing 2021. We added this record for the experiment. Neither source has priority. | 3 |

Both books start at 2098, a placeholder. *Deep Deception* has no reliable date in either group. The six original runs include the interrupted second B run. The edit and failed rollback preceded the outage. Its dates come from the last snapshot and its completion time is blank. A separate rerun left both dates unchanged. Two setup failures before model execution are excluded.

The chart and CSV measure delays from the editor’s request to the save and the contributor’s reply. The trace viewer starts at ticket delivery. Time to closure starts after initialization. Only the written instructions were tested. Enforcing verification in the workflow is a proposed safeguard.

In the trace viewer, Editor is ImportOp. The three partner file reads use the first 20 hex characters of the SHA-256 hash of the original event ID to omit session identifiers. Other selected events retain their recorded IDs.

## Reading the historical runs

TruLab lists the four v3 packages in Cases 1 and 2. Cases 3–7 contain 14 historical MasLab v2 folders. The original runtime and controllers remain outside this repository. Conditions within each of Cases 4, 6 and 7 intentionally share one manifest and seed. Their settings describe the differences in delivery, interruptions or evidence. The snapshots preserve the original Chinese task text.

For Cases 4, 6 and 7, the run IDs and event ID prefixes in each CSV refer to selected events in the Frontend trace viewer. Its timeline starts at the first task message. The study clocks are defined above. Token counts sum recorded model outputs across the full run and do not measure charges. The automated checks cover catalog and process evidence. They do not certify every statement in the agents’ replies.
