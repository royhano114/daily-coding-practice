# Day 24: Greedy

Two greedy exercises in `greedy.py`:

- `max_non_overlapping(intervals)` — the largest set of intervals that
  do not overlap. Sort by end time and always take the interval that
  finishes first; that choice can never hurt, because it leaves the
  most room for everything after it.
- `min_meeting_rooms(intervals)` — the fewest rooms needed so no two
  overlapping meetings share one. Sweep start/end events in time order
  and track how many meetings are live at once; the peak is the answer.
  Ends are processed before starts at the same time, so back-to-back
  meetings can share a room.

The greedy pattern: make the locally best choice, never reconsider it,
and be able to argue why that choice is always safe.

Run the self-tests:

```bash
python3 day-24/greedy.py
```
