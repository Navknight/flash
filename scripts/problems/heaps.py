import heapq
import random
from collections import Counter

from .common import ints, problem, size, word


def kth_stream_case(k):
    nums = ints(min(k, 6), -50, 50)
    return random.randint(1, len(nums)), nums, ints(k, -50, 50)


@problem(
    "Kth Largest Element In a Stream", "Easy", "k:int nums:ints add:ints",
    "A stream starts with the values in nums. Then the values in add arrive one by one. After each new value, report the kth largest value seen so far, counting duplicates.",
    "the kth largest after each value of add",
    ["1 <= k <= nums.length <= 1000", "1 <= add.length <= 1000", "-10^4 <= value <= 10^4"],
    [(2, [4, 7, 1], [5, 9]), (1, [3], [2])],
    kth_stream_case,
)
def kth_stream(k, nums, add):
    out = []
    for x in add:
        nums.append(x)
        out.append(sorted(nums)[-k])
    return out


@problem(
    "Last Stone Weight", "Easy", "stones:ints",
    "Given an array stones of weights, each turn smash the two heaviest stones. If they weigh the same, both are destroyed. Otherwise the heavier one keeps the difference. Return the weight of the last stone, or 0 if none is left.",
    "the last weight",
    ["1 <= stones.length <= 1000", "1 <= stones[i] <= 1000"],
    [([4, 9, 3],), ([5, 5],)],
    lambda k: (ints(k, 1, 300),),
)
def last_stone(stones):
    while len(stones) > 1:
        stones.sort()
        a, b = stones.pop(), stones.pop()
        if a != b:
            stones.append(a - b)
    return stones[0] if stones else 0


def closest_case(k):
    while True:
        points = [[random.randint(-60, 60), random.randint(-60, 60)] for _ in range(size(k))]
        count = random.randint(1, len(points))
        d = sorted(x * x + y * y for x, y in points)
        if (count == len(d) or d[count - 1] < d[count]) and len(set(map(tuple, points))) == len(points):
            return points, count


@problem(
    "K Closest Points to Origin", "Medium", "points:rows k:int",
    "Given an array points where each entry is x y, return the k points closest to (0, 0). The answer is always unique.",
    "one point per line, sorted by x and then by y",
    ["1 <= k <= points.length <= 1000", "-10^4 <= x, y <= 10^4"],
    [([[1, 5], [-2, 2], [0, 4]], 2), ([[3, 3]], 1)],
    closest_case,
)
def k_closest(points, k):
    return sorted(sorted(points, key=lambda p: p[0] ** 2 + p[1] ** 2)[:k])


def kth_case(k):
    nums = ints(k, -200, 200)
    return nums, random.randint(1, len(nums))


@problem(
    "Kth Largest Element In An Array", "Medium", "nums:ints k:int",
    "Given an integer array nums and an integer k, return the kth largest value in sorted order, counting duplicates. Try to solve it without sorting the whole array.",
    "the kth largest value",
    ["1 <= k <= nums.length <= 1000", "-10^4 <= nums[i] <= 10^4"],
    [([4, 8, 2, 8, 1], 2), ([6], 1)],
    kth_case,
)
def kth_largest(nums, k):
    return sorted(nums)[-k]


@problem(
    "Task Scheduler", "Medium", "tasks:str n:int",
    "A CPU runs the tasks in the string tasks, where each letter is a kind of task. Each task takes one unit of time, in any order. Two tasks of the same kind must be at least n units apart, and the CPU may stay idle. Return the least time needed to finish all tasks.",
    "the least time",
    ["1 <= tasks.length <= 1000", "tasks contains only uppercase English letters.", "0 <= n <= 100"],
    [("AABBA", 2), ("XYZ", 3)],
    lambda k: (word(size(k), "ABCDE"[:random.randint(1, 5)]), random.randint(0, 6)),
)
def task_scheduler(tasks, n):
    counts = Counter(tasks).values()
    top = max(counts)
    return max(len(tasks), (top - 1) * (n + 1) + sum(c == top for c in counts))


def twitter_case(k):
    ops, tweet = [], 0
    for _ in range(size(k, 80) + 3):
        user = random.randint(1, 4)
        other = random.choice([u for u in range(1, 5) if u != user])
        op = random.choice(["post", "post", "feed", "follow", "unfollow"])
        if op == "post":
            tweet += 1
            ops.append(f"post {user} {tweet + 100}")
        elif op == "feed":
            ops.append(f"feed {user}")
        else:
            ops.append(f"{op} {user} {other}")
    return (ops + ["feed 1"],)


@problem(
    "Design Twitter", "Medium", "ops:ops",
    "Design a small social feed. 'post user tweet' publishes a tweet id. 'follow a b' and 'unfollow a b' make user a follow or stop following user b. 'feed user' lists the 10 most recent tweets by the user and everyone they follow, newest first.",
    "one line for every feed, with the tweet ids, or none if it is empty",
    ["1 <= ops.length <= 1000", "1 <= user <= 500", "All tweet ids are distinct. Users never follow themselves."],
    [(["post 1 50", "follow 2 1", "post 2 60", "feed 2", "unfollow 2 1", "feed 2"],), (["feed 3"],)],
    twitter_case,
)
def twitter(ops):
    posts, follows, out = [], {}, []
    for op in ops:
        name, user, *rest = op.split()
        seen = follows.setdefault(user, {user})
        if name == "post":
            posts.append((user, rest[0]))
        elif name == "follow":
            seen.add(rest[0])
        elif name == "unfollow":
            seen.discard(rest[0])
        else:
            out.append([t for u, t in reversed(posts) if u in seen][:10] or ["none"])
    return out


@problem(
    "Find Median From Data Stream", "Hard", "nums:ints",
    "The values in nums arrive one by one. After each value, report the median of all values seen so far.",
    "the median after each value, one per line, with exactly one decimal place",
    ["1 <= nums.length <= 1000", "-10^5 <= nums[i] <= 10^5"],
    [([5, 2, 8],), ([1, 4],)],
    lambda k: (ints(k, -300, 300),),
)
def median_stream(nums):
    low, high, out = [], [], []
    for x in nums:
        heapq.heappush(low, -heapq.heappushpop(high, x))
        if len(low) > len(high):
            heapq.heappush(high, -heapq.heappop(low))
        median = high[0] if len(high) > len(low) else (high[0] - low[0]) / 2
        out.append([f"{median:.1f}"])
    return out
