import random

from .common import ints, problem, size

LIMITS = ["1 <= intervals.length <= 1000", "0 <= start < end <= 10^6"]


def spans(k, high=300, longest=40):
    starts = [random.randint(0, high) for _ in range(size(k, 80))]
    return [[s, s + random.randint(1, longest)] for s in starts]


def merge(intervals):
    out = []
    for a, b in sorted(intervals):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


@problem(
    "Insert Interval", "Medium", "intervals:rows newInterval:ints",
    "intervals is sorted by start and its entries do not overlap. Insert newInterval, merging where needed. Intervals that share an end point count as overlapping.",
    "the resulting intervals, one per line, sorted",
    LIMITS + ["newInterval.length == 2"],
    [([[1, 3], [6, 8], [10, 12]], [7, 10]), ([[4, 5]], [1, 2])],
    lambda k: (merge(spans(k, 600, 12)), (lambda s: [s, s + random.randint(1, 60)])(random.randint(0, 600))),
)
def insert_interval(intervals, newInterval):
    return merge(intervals + [newInterval])


@problem(
    "Merge Intervals", "Medium", "intervals:rows",
    "Given an array of intervals, merge all that overlap. Intervals that share an end point count as overlapping.",
    "the merged intervals, one per line, sorted",
    LIMITS,
    [([[5, 8], [1, 4], [3, 6], [10, 11]],), ([[2, 3], [3, 7]],)],
    lambda k: (spans(k, 600, 20),),
)
def merge_intervals(intervals):
    return merge(intervals)


@problem(
    "Non Overlapping Intervals", "Medium", "intervals:rows",
    "Given an array of intervals, return the fewest intervals you need to remove so that the rest do not overlap. Intervals that only share an end point do not overlap.",
    "the number of intervals to remove",
    LIMITS,
    [([[1, 4], [3, 5], [5, 7]],), ([[1, 2], [1, 2]],)],
    lambda k: (spans(k),),
)
def erase_overlap(intervals):
    end, kept = -1, 0
    for a, b in sorted(intervals, key=lambda x: x[1]):
        if a >= end:
            end, kept = b, kept + 1
    return len(intervals) - kept


def rooms(intervals):
    return max(sum(a <= t < b for a, b in intervals) for t, _ in intervals)


@problem(
    "Meeting Rooms", "Easy", "intervals:rows",
    "Each entry of intervals is the start and end of a meeting. Return true if one person can attend all of them. A meeting may start at the moment another one ends.",
    "true or false",
    LIMITS,
    [([[0, 5], [8, 9], [5, 8]],), ([[1, 4], [3, 6]],)],
    lambda k: (random.sample(m, len(m)) if (m := merge(spans(k, 900, 9))) and k % 2 else spans(k, 900, 9),),
)
def meeting_rooms(intervals):
    return rooms(intervals) == 1


@problem(
    "Meeting Rooms II", "Medium", "intervals:rows",
    "Each entry of intervals is the start and end of a meeting. Return the fewest rooms needed to hold all of them. A room is free again at the moment its meeting ends.",
    "the number of rooms",
    LIMITS,
    [([[0, 10], [2, 5], [5, 7]],), ([[3, 4]],)],
    lambda k: (spans(k),),
)
def meeting_rooms_ii(intervals):
    return rooms(intervals)


@problem(
    "Minimum Interval to Include Each Query", "Hard", "intervals:rows queries:ints",
    "The size of an interval is end - start + 1. For every value in queries, return the size of the smallest interval that contains it (both ends included), or -1 if there is none.",
    "the answers in order",
    ["1 <= intervals.length, queries.length <= 1000", "0 <= start < end <= 10^6"],
    [([[1, 5], [3, 4], [6, 9]], [4, 2, 10]), ([[2, 3]], [3])],
    lambda k: (spans(k, 200), ints(k, 0, 240, 60)),
)
def min_interval(intervals, queries):
    return [min((b - a + 1 for a, b in intervals if a <= q <= b), default=-1) for q in queries]
