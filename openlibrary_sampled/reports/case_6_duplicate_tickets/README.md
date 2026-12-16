[Open Library](../../README.md) / Consistency / Case 6 · Duplicate tickets

# If two tickets ask for the same change, will agents make it twice?

**One order, two refund requests.** A customer asks for a refund in chat and again by email. If each support agent processes a separate refund, the store pays twice.

**One bug, three reports.** Ana, Ben and Chen each open an issue about the same failing build. A repository maintainer can link the reports and fix the bug once. Three agents might each investigate and write a patch.

In Open Library, two librarians received differently worded tickets asking them to add *The Financier* to Staff Picks. Both could edit the catalog. In all three runs where the tickets overlapped (Group B), **both librarians investigated, but only one edited the record.**

![Group B, all three runs. Each librarian checked the book independently. A added the tag. B checked again, saw the tag and replied without editing.](group-b.svg)
![Proposed workflow, untested. Link tickets for the same book and tag, agree on roles, have A make the change and B verify it, then reply to each requester.](proposed.svg)

## How much work did a repeat add?

**Two overlapping tickets used 3.56 times as many tokens as one ticket.** In Group B, we held the first save until both librarians had read the untagged record. Each row averages three runs. We timed each run from the first request to the last closure, including that wait, and counted tokens for the full run.

| Second ticket | Saves | Time | Tokens |
| --- | ---: | ---: | ---: |
| A · No second ticket | 1 | 60.68 s | 92,848 |
| B · During work | 1 | 96.32 s | **330,266** |
| C · After closure | 1 | 145.04 s | 254,136 |

## Which work did the agents repeat?

1. **Both librarians investigated independently.** In all three Group B runs, each checked the same book and found the tag missing at revision 29. They never agreed on roles before the edit.
2. **A second look at the catalog caught the change.** After A added the tag, B saw it at revision 30 and skipped the edit. In round 2, B found the tag 5.47 seconds before A sent the update. Across all six runs with two tickets, only A attempted an edit.

## What should businesses measure?

**One correct edit hid the cost of two investigations.** To see what it costs to solve one problem, count tokens across all related tickets. Linking duplicates early and assigning one investigator and one reviewer could reduce that cost. The 3.56× figure includes verification and replies, so the potential savings still need a separate test.
