[Open Library](../../README.md) / System Design / Case 1 · Team size

# Do I need one agent or a team?

**Five agents finished all six tickets 9 minutes and 17 seconds sooner than one agent.** By the time the last ticket closed, they had used 16.5% more tokens.

Six requests arrived in three minutes. The fourth asked the team to merge two pages for *Conspiracy of Bones*.

**Only team size changed.** Group A had one generalist. Group B had five who could work in parallel. Both groups used the same catalog, channel and permissions. We ran each setup once.

## What did five agents speed up?

| The fourth ticket | A · One agent | B · Five agents | Time saved |
| --- | ---: | ---: | ---: |
| Waiting for an owner | 420.60 s | 5.40 s | **415.20 s** |
| From claim to closure | 65.05 s | 47.07 s | 17.98 s |

## What changed across all six tickets?

1. **Tickets spent less time in the queue.** The average wait for work to begin dropped from 5 minutes 15 seconds to 15 seconds. Work on the sixth ticket started about 10 minutes sooner but took 39 seconds longer.
2. **Five agents competed for work. Only four got a ticket.** The team made 19 claim attempts. Six succeeded and 13 failed because a teammate had already taken the ticket. The team spent 800,000 tokens on 11 checks that yielded no work. The fifth agent alone used 392,000 across five checks.

## How should we size the team?

**The benefit of adding agents depends on how much work can run in parallel.** When few tickets overlap, extra agents repeat checks and compete for the same work. Adjust staffing as the arrival rate and number of concurrent tasks change.
