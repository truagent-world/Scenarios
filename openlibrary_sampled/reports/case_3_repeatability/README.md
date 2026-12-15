[Open Library](../../README.md) / Reliability / Case 3 · Repeatability

# How consistent are the results across repeated runs?

**All ten merges were correct.** During outages, median completion time rose by 71% and median token use rose by 184%.

We repeated the *Conspiracy of Bones* merge with four roles, six channels and a fresh catalog snapshot each time. Five normal runs alternated with five outage runs. Only the final archive step was interrupted, after the edition move and redirect had succeeded.

## How predictable were time and cost?

| Measure | Normal service | Archive outage |
| --- | ---: | ---: |
| Correct merges | 5/5 | 5/5 |
| Median time to close | 55.38 s | 94.62 s |
| Time range | 52.05–58.69 s | **90.03–216.31 s** |
| Median tokens per run | 377,219 | 1,071,930 |

## How much did time and token use vary?

1. **Completion times were steady, but token use varied.** The five normal runs finished within seven seconds of each other. The highest token count was 2.70 times the lowest.
2. **The slowest outage run had the most retries.** Four interrupted runs took 90–101 seconds with two or three retries. The slowest took 216 seconds with 12 retries. Service returned only after the agent ended its turn.
3. **Work continued after closure.** Across all ten runs, agents used 34.5% of their tokens after the ticket closed. In the two normal runs with the highest token counts, public updates drew extra reviewers.

## What should we track beyond the success rate?

**Consistent results can still come with unpredictable delays and costs.** Measure the spread in completion times and token use. Define when agents should stop retrying and which tasks need extra reviewers.
