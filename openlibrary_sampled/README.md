# Open Library case studies

Six cataloging requests arrive in three minutes in the [Open Library scenario](scenario.json). Each case uses that setting to test a decision about staffing, handoffs or recovery.

The fourth request arrives at **T+90 s**. A reader found [two pages for *Conspiracy of Bones*](events/community_report_conspiracy.md). The team must move an edition to the right work and redirect the duplicate. The first two studies follow that request through the queue. The last two isolate the merge.

## How should I design my agent system?

| Study | Question | What we observed |
| --- | --- | --- |
| [Case 1 · Team size](reports/case_1_team_size/README.md) | How much sooner can five agents pick up a ticket? | The fourth ticket waited 5.40 seconds with five agents and 420.60 with one. |
| [Case 2 · Division of labor](reports/case_2_division_of_labor/README.md) | What does a handoff cost? | Three roles could move the edition. The request went to one busy group and waited 206.65 seconds. |

## Can I trust my agent system?

| Study | Question | What we observed |
| --- | --- | --- |
| [Case 5 · Recovery and safe stops](reports/case_5_recovery/README.md) | When should a team resume a partial merge or stop? | After service returned, only the last write was needed. Missing evidence, limited authority and a faulty handoff called for three different responses. |
| [Case 3 · Repeatability](reports/case_3_repeatability/README.md) | How predictable are ten successful merges? | All ten passed. During outages, closing time ranged from 90.03 to 216.31 seconds. |

## What is in the repository?

Each study under [reports](reports/) includes a chart, recorded results, historical MasLab v2 configuration snapshots and run identifiers.

The [scenario index](cases/README.md) maps each study to its configurations, original package names and run counts. Channel counts refer to business channels. Each ticket also gets its own discussion.

| Study | Scenarios | Environment |
| --- | --- | --- |
| Case 1 · Team size | [One generalist](cases/c1_1generalist_1channel/scenario.json) · [Five generalists](cases/c1_5generalists_1channel/scenario.json) | TruLab v3 adaptations |
| Case 2 · Division of labor | [Five generalists](cases/c2_5generalists_6channels/scenario.json) · [Five specialists](cases/c2_5specialists_6channels/scenario.json) | TruLab v3 adaptations |
| Case 3 · Repeatability | [Normal](cases/c3_v0_normal/) · [Outage](cases/c3_v1_archive_outage/) · Five runs each | Historical MasLab v2 |
| Case 5 · Recovery | [Normal](cases/c5_v0_normal/) · [Outage](cases/c5_v1_archive_outage/) · [Missing evidence](cases/c5_v2_missing_evidence/) · [LIT only](cases/c5_v3_lit_only/) · [Incorrect handoff](cases/c5_v4_incorrect_handoff/) | Historical MasLab v2 |

Cases 3 and 5 each include their own copy of every scenario used. Repeating those studies requires the original MasLab runtime and controller.

For the origin of the catalog data and issue samples, see the [sampling report](reports/openlibrary_sampled_sampling_report.md).
