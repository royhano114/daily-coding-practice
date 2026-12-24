"""Day 24: Greedy algorithms.

Two classic greedy exercises:

- max_non_overlapping(intervals): the largest set of intervals that do
  not overlap. Sorting by end time and always taking the interval that
  finishes first leaves the most room for everything after it.
- min_meeting_rooms(intervals): the fewest rooms needed so no two
  overlapping meetings share a room. Sweep start/end events in time
  order, counting how many meetings are live at once; the peak is the
  answer. Ends are processed before starts at the same time, so a
  meeting ending at 10 and one starting at 10 can share a room.
"""


def max_non_overlapping(intervals):
    """Return a maximum-size list of non-overlapping (start, end) pairs."""
    chosen = []
    last_end = None
    for start, end in sorted(intervals, key=lambda iv: (iv[1], iv[0])):
        if last_end is None or start >= last_end:
            chosen.append((start, end))
            last_end = end
    return chosen


def min_meeting_rooms(intervals):
    """Return the minimum number of rooms needed for (start, end) pairs."""
    # (time, delta): end (-1) sorts before start (+1) at the same time.
    events = []
    for start, end in intervals:
        events.append((start, 1))
        events.append((end, -1))
    rooms = peak = 0
    for _, delta in sorted(events):
        rooms += delta
        peak = max(peak, rooms)
    return peak


if __name__ == "__main__":
    assert max_non_overlapping([]) == []
    assert max_non_overlapping([(1, 3), (2, 4), (3, 5)]) == [(1, 3), (3, 5)]
    assert max_non_overlapping([(1, 10), (2, 3), (4, 5), (6, 7)]) == [
        (2, 3),
        (4, 5),
        (6, 7),
    ]
    # Touching intervals do not overlap.
    assert max_non_overlapping([(0, 1), (1, 2), (2, 3)]) == [(0, 1), (1, 2), (2, 3)]

    assert min_meeting_rooms([]) == 0
    assert min_meeting_rooms([(1, 3)]) == 1
    assert min_meeting_rooms([(1, 3), (3, 5)]) == 1
    assert min_meeting_rooms([(1, 4), (2, 5), (3, 6)]) == 3
    assert min_meeting_rooms([(1, 4), (2, 3), (4, 6), (5, 7)]) == 2

    print("All greedy self-tests passed.")
