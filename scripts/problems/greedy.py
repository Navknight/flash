import random
from collections import Counter

from .common import ints, problem, size, word


@problem(
    "Maximum Subarray", "Medium", "nums:ints",
    "Given an integer array nums, return the largest sum of a non-empty contiguous subarray.",
    "the largest sum",
    ["1 <= nums.length <= 1000", "-10^4 <= nums[i] <= 10^4"],
    [([3, -5, 4, 2, -1, 3],), ([-7],)],
    lambda k: (ints(k, -60, 50),),
)
def max_subarray(nums):
    best = total = nums[0]
    for x in nums[1:]:
        total = max(x, total + x)
        best = max(best, total)
    return best


def jumps(nums):
    count = end = far = 0
    for i in range(len(nums) - 1):
        far = max(far, i + nums[i])
        if i == end:
            if far == i:
                return -1
            count, end = count + 1, far
    return count


@problem(
    "Jump Game", "Medium", "nums:ints",
    "You start at index 0 of nums, and nums[i] is the furthest you can jump forward from index i. Return true if you can reach the last index.",
    "true or false",
    ["1 <= nums.length <= 1000", "0 <= nums[i] <= 10^5"],
    [([1, 3, 0, 0, 2],), ([2, 1, 0, 4],)],
    lambda k: (ints(k, 0, 3 if k < 4 else random.choice([4, 8])),),
)
def jump_game(nums):
    return jumps(nums) >= 0


@problem(
    "Jump Game II", "Medium", "nums:ints",
    "You start at index 0 of nums, and nums[i] is the furthest you can jump forward from index i. Return the fewest jumps to reach the last index. It can always be reached.",
    "the number of jumps",
    ["1 <= nums.length <= 1000", "0 <= nums[i] <= 1000"],
    [([2, 4, 1, 1, 1],), ([6],)],
    lambda k: (ints(k, 1, random.choice([3, 8])),),
)
def jump_game_ii(nums):
    return jumps(nums)


def gas_case(k):
    while True:
        n = size(k)
        gas, cost = [random.randint(0, 40) for _ in range(n)], [random.randint(0, 40) for _ in range(n)]
        if random.random() < 0.8:
            gas[random.randrange(n)] += max(0, sum(cost) - sum(gas)) + random.randint(0, 2)
        starts = [i for i in range(n) if can_drive(gas, cost, i)]
        if len(starts) <= 1:
            return gas, cost


def can_drive(gas, cost, start):
    tank = 0
    for i in range(len(gas)):
        j = (start + i) % len(gas)
        tank += gas[j] - cost[j]
        if tank < 0:
            return False
    return True


@problem(
    "Gas Station", "Medium", "gas:ints cost:ints",
    "There are n gas stations on a circular road. Station i has gas[i] units of fuel, and driving from it to the next one takes cost[i]. You start with an empty tank. Return the station from which you can drive around once, or -1 if there is none. If one exists, it is unique.",
    "the 0-based index or -1",
    ["1 <= n <= 1000", "0 <= gas[i], cost[i] <= 10^5"],
    [([2, 6, 1], [4, 2, 3]), ([3, 1], [4, 2])],
    gas_case,
)
def gas_station(gas, cost):
    return next((i for i in range(len(gas)) if can_drive(gas, cost, i)), -1)


def hand_case(k):
    group = random.randint(1, 4)
    hand = []
    for _ in range(size(k, 30)):
        x = random.randint(0, 20)
        hand += range(x, x + group)
    if random.random() < 0.4:
        hand[random.randrange(len(hand))] += 1
    random.shuffle(hand)
    return hand, group


@problem(
    "Hand of Straights", "Medium", "hand:ints groupSize:int",
    "Given the card values in hand, return true if they can be split into groups of groupSize cards where each group is consecutive values.",
    "true or false",
    ["1 <= groupSize <= hand.length <= 1000", "0 <= hand[i] <= 10^9"],
    [([4, 2, 3, 3, 5, 4], 3), ([1, 2, 4], 3)],
    hand_case,
)
def straights(hand, groupSize):
    counts = Counter(hand)
    for x in sorted(counts):
        n = counts[x]
        if n:
            for y in range(x, x + groupSize):
                counts[y] -= n
                if counts[y] < 0:
                    return False
    return True


@problem(
    "Merge Triplets to Form Target Triplet", "Medium", "triplets:rows target:ints",
    "Each entry of triplets has three integers. An operation picks two entries and replaces one of them with the position-wise maximum of both. Return true if target can appear among the entries after any number of operations.",
    "true or false",
    ["1 <= triplets.length <= 1000", "target.length == 3", "1 <= value <= 1000"],
    [([[2, 5, 3], [1, 8, 4], [1, 7, 5]], [2, 7, 5]), ([[3, 4, 5]], [3, 4, 6])],
    lambda k: ([ints(2, 1, 6) for _ in range(size(k, 50))], ints(2, 3, 6)),
)
def merge_triplets(triplets, target):
    good = [t for t in triplets if all(a <= b for a, b in zip(t, target))]
    return all(any(t[i] == target[i] for t in good) for i in range(3))


@problem(
    "Partition Labels", "Medium", "s:str",
    "Split the string s into as many parts as possible so that each letter appears in at most one part. Return the lengths of the parts in order.",
    "the lengths",
    ["1 <= s.length <= 500", "s contains only lowercase English letters."],
    [("abacdcef",), ("xyzx",)],
    lambda k: ("".join(word(random.randint(1, 4 + k), letters) for letters in ("abc", "def", "gh", "ijkl", "mn")[:1 + k // 2]),),
)
def partition_labels(s):
    out, start, end = [], 0, 0
    for i, c in enumerate(s):
        end = max(end, s.rindex(c))
        if i == end:
            out.append(end - start + 1)
            start = end + 1
    return out


def star_case(k):
    s = ""
    for _ in range(size(k, 30)):
        i = random.randint(0, len(s))
        s = s[:i] + "()" + s[i:]
    return ("".join(random.choice("*(") if random.random() < 0.2 else c for c in s),)


@problem(
    "Valid Parenthesis String", "Medium", "s:str",
    "Given a string s of '(', ')' and '*', where each '*' can be '(', ')' or nothing, return true if s can be a valid parenthesis string.",
    "true or false",
    ["1 <= s.length <= 100"],
    [("(*))",), (")*(",)],
    star_case,
)
def valid_stars(s):
    reach = {0}
    for c in s:
        steps = {"(": (1,), ")": (-1,), "*": (-1, 0, 1)}[c]
        reach = {d + x for d in reach for x in steps if d + x >= 0}
    return 0 in reach
