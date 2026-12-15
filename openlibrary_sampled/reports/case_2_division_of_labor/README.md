[Open Library](../../README.md) / System Design / Case 2 · Division of labor

# Should agents handle whole tickets or specialize?

**Both teams completed all six tickets correctly. The specialists took two minutes longer and used 2.23 times as many tokens.**

We gave each team five agents, six channels and the same six tickets. Generalists could claim and finish any ticket. Specialists had role-specific notes, channel access and permissions. Both teams needed approval for extra work. We ran each setup once.

## Where did the handoffs add time?

The fourth ticket concerned two pages for *Conspiracy of Bones*. A generalist could move the edition and approve the redirect. On the specialist team, only the lead librarian could approve it.

| Measure | Generalists | Specialists |
| --- | ---: | ---: |
| Failed claims across six tickets | 6 | 1 |
| Fourth ticket, claim to close | 97.04 s | 404.83 s |
| Edition move to redirect approval | 5.45 s | 44.58 s |
| All six tickets closed | 392.0 s | 512.9 s |

## What changed when agents specialized?

1. **Fewer tickets drew competing claims.** Generalists competed for five of the six tickets. Specialists competed for just one.
2. **The fourth ticket stalled at the handoff.** Three roles could move the edition. Only the busy importer received the request and started 206.65 seconds later.
3. **Redirect approval took longer.** The time from moving the edition to approving the redirect rose from 5.45 to 44.58 seconds. The importer spent about 31.5 seconds checking the move and reporting back.
4. **The specialist team used more tokens on revisions.** On ticket 3, the specialist revised the draft 18 times. After the first draft, the team used 7.9 times as many tokens as the generalists.

## Which steps need independent review?

**Keep responsibilities clear and assignments flexible.** Let available agents handle work they are authorized to do. Reserve independent review for key decisions, such as approving a redirect before closure.
