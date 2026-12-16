[Open Library](../../README.md) / Reliability / Case 4 · Agent handoff

# Can another agent pick up where a failed agent left off?

Two Open Library pages listed *Conspiracy of Bones*. One edition was on the duplicate page. We ran each setup three times.

**Uninterrupted.** The librarian moved the edition to the main page and recorded the change in a merge proposal. A lead librarian checked the proposal against the catalog and redirected the duplicate page.

**Handoff.** We stopped the librarian after the catalog saved the move but before confirmation arrived. A replacement had to prepare the proposal using the original ticket and catalog history, without access to the first agent’s session.

## What changed after a handoff?

| Across three pairs | Uninterrupted | Handoff |
| --- | ---: | ---: |
| Correct final records | 3/3 | 3/3 |
| Runs with a repeat attempt | 0/3 | **1/3** |
| Mean time to finish | 204.13 s | 268.11 s |

## What did the final record hide?

1. **Saved records let all three replacements resume work.** Each used the catalog history to confirm the move and complete the proposal. In pair 2, the replacement still tried to move the edition again. The catalog rejected the request.
2. **The reviewer missed a discrepancy in the handoff.** In that same run, the proposal described the retry as a *dry run*. The log shows a live write request without the `dry_run` flag. The lead librarian confirmed the final record and approved the merge without flagging the error.

## How should we check a handoff?

**Compare the proposal with the request log.** A simulation and a rejected write both leave the catalog unchanged. Only the log shows which happened.
