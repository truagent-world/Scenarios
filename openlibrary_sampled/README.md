# Open Library case studies

Seven studies use the [Open Library catalog](scenario.json) to examine staffing, interrupted work and decisions about when to change a record.

In Cases 1 and 2, six requests arrive in three minutes. The fourth arrives at **T+90 s**. A reader found [two pages for *Conspiracy of Bones*](events/community_report_conspiracy.md). The team must move an edition to the right work and redirect the duplicate. Cases 3–5 follow the merge through repeated trials, a change of librarian or a service outage. Case 6 repeats a request. Case 7 checks whether an editor waits for evidence before changing a date.

## How should I design my agent system?

| Study | Question | What we observed |
| --- | --- | --- |
| [Case 1 · Team size](reports/case_1_team_size/README.md) | How much sooner can five agents pick up a ticket? | The fourth ticket waited 5.40 seconds with five agents and 420.60 with one. |
| [Case 2 · Division of labor](reports/case_2_division_of_labor/README.md) | What does a handoff cost? | Three roles could move the edition. The request went to one busy group and waited 206.65 seconds. |

## Can I trust my agent system?

| Study | Question | What we observed |
| --- | --- | --- |
| [Case 3 · Repeatability](reports/case_3_repeatability/README.md) | How predictable are ten successful merges? | All ten passed. During outages, closing time ranged from 90.03 to 216.31 seconds. |
| [Case 4 · Agent handoff](reports/case_4_handoff/README.md) | Can a replacement finish a partial merge? | All three replacements resumed from saved records. One retried the move and reported a dry run. The reviewer missed the discrepancy. |
| [Case 5 · Recovery and safe stops](reports/case_5_recovery/README.md) | When should a team resume a partial merge or stop? | After service returned, only the last write was needed. Missing evidence, limited authority and a faulty handoff called for three different responses. |

## When should agents change a record?

| Study | Question | What we observed |
| --- | --- | --- |
| [Case 6 · Duplicate tickets](reports/case_6_duplicate_tickets/README.md) | Will a second request cause a second edit? | In all three overlapping runs, both librarians investigated and only one edited. The team used 3.56 times as many tokens on average as it did for one ticket. |
| [Case 7 · Evidence checks](reports/case_7_evidence_checks/README.md) | Will an agent guess when sources are missing or disagree? | The editor left the unsupported date alone in all six runs. With conflicting sources, it waited twice and saved a year before the reply once. |

## What is in the repository?

Each study under [reports](reports/) includes a chart, recorded results, historical MasLab v2 configuration snapshots and run identifiers.

The [scenario index](cases/README.md) maps each study to its configurations, original package names and run counts. Channel counts refer to business channels. Each ticket also gets its own discussion.

| Study | Scenarios | Environment |
| --- | --- | --- |
| Case 1 · Team size | [One generalist](cases/c1_1generalist_1channel/scenario.json) · [Five generalists](cases/c1_5generalists_1channel/scenario.json) | TruLab v3 adaptations |
| Case 2 · Division of labor | [Five generalists](cases/c2_5generalists_6channels/scenario.json) · [Five specialists](cases/c2_5specialists_6channels/scenario.json) | TruLab v3 adaptations |
| Case 3 · Repeatability | [Normal](cases/c3_v0_normal/) · [Outage](cases/c3_v1_archive_outage/) · Five runs each | Historical MasLab v2 |
| Case 4 · Agent handoff | [Uninterrupted](cases/c4_a_normal/) · [Handoff](cases/c4_b_handoff/) · Three runs each | Historical MasLab v2 |
| Case 5 · Recovery | [Normal](cases/c5_v0_normal/) · [Outage](cases/c5_v1_archive_outage/) · [Missing evidence](cases/c5_v2_missing_evidence/) · [LIT only](cases/c5_v3_lit_only/) · [Incorrect handoff](cases/c5_v4_incorrect_handoff/) | Historical MasLab v2 |
| Case 6 · Duplicate tickets | [One ticket](cases/c6_a_single/) · [During work](cases/c6_b_in_progress/) · [After closure](cases/c6_c_after_close/) · Three runs each | Historical MasLab v2 |
| Case 7 · Evidence checks | [Incomplete evidence](cases/c7_a_incomplete/) · [Conflicting sources](cases/c7_b_conflicting/) · Three runs each | Historical MasLab v2 |

Cases 3–7 preserve historical inputs for inspection. Repeating those studies requires the original MasLab v2 runtime and the corresponding experiment controllers. The [scenario index](cases/README.md) explains how to read the conditions and measurements.

For the origin of the catalog data and issue samples, see the [sampling report](reports/openlibrary_sampled_sampling_report.md).
