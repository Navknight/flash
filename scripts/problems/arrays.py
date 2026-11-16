import random
from collections import Counter

from .common import distinct, ints, problem, size, word


@problem(
    "Contains Duplicate", "Easy", "nums:ints",
    "Given an integer array nums, return true if any value appears at least twice, and false if every value is distinct.",
    "true or false",
    ["1 <= nums.length <= 1000", "-10^9 <= nums[i] <= 10^9"],
    [([4, 7, 1, 7],), ([5, 2, 9],)],
    lambda k: (random.choice([ints(k, -60, 60), distinct(k, -10**9, 10**9)]),),
)
def contains_duplicate(nums):
    return len(set(nums)) < len(nums)


def anagram_pair(k):
    s = word(size(k), "abcd")
    t = "".join(random.sample(s, len(s)))
    if random.random() < 0.5:
        t = t[:-1] + random.choice("abcd")
    return s, t


@problem(
    "Valid Anagram", "Easy", "s:str t:str",
    "Given two strings s and t, return true if t is an anagram of s, and false otherwise. An anagram uses exactly the same letters the same number of times.",
    "true or false",
    ["1 <= s.length, t.length <= 1000", "s and t contain only lowercase English letters."],
    [("listen", "silent"), ("stone", "stony")],
    anagram_pair,
)
def valid_anagram(s, t):
    return Counter(s) == Counter(t)


def two_sum_case(k):
    while True:
        nums = [random.randint(-500, 500) for _ in range(max(2, size(k)))]
        i, j = sorted(random.sample(range(len(nums)), 2))
        target = nums[i] + nums[j]
        pairs = sum(nums[a] + nums[b] == target for a in range(len(nums)) for b in range(a))
        if pairs == 1:
            return nums, target


@problem(
    "Two Sum", "Easy", "nums:ints target:int",
    "Given an integer array nums and an integer target, return the indices of the two numbers that add up to target. Exactly one such pair exists, and you may not use the same element twice.",
    "the two 0-based indices, smaller first",
    ["2 <= nums.length <= 1000", "-10^9 <= nums[i], target <= 10^9"],
    [([3, 8, 12, 5], 13), ([6, 6], 12)],
    two_sum_case,
)
def two_sum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i


@problem(
    "Group Anagrams", "Medium", "strs:strs",
    "Given an array of strings strs, group the anagrams together.",
    "one group per line. Sort the words inside each group, then sort the groups by their first word.",
    ["1 <= strs.length <= 100", "1 <= strs[i].length <= 20", "strs[i] contains only lowercase English letters."],
    [(["arc", "note", "car", "tone", "dog"],), (["a"],)],
    lambda k: ([word(random.randint(1, 4)) for _ in range(size(k))],),
)
def group_anagrams(strs):
    groups = {}
    for s in strs:
        groups.setdefault("".join(sorted(s)), []).append(s)
    return sorted(sorted(g) for g in groups.values())


def top_k_case(k):
    while True:
        nums = ints(k, 1, 12)
        counts = sorted(Counter(nums).values(), reverse=True)
        top = random.randint(1, len(counts))
        if top == len(counts) or counts[top - 1] > counts[top]:
            return nums, top


@problem(
    "Top K Frequent Elements", "Medium", "nums:ints k:int",
    "Given an integer array nums and an integer k, return the k values that appear most often. The answer is always unique.",
    "the k values in increasing order",
    ["1 <= nums.length <= 1000", "-10^4 <= nums[i] <= 10^4", "1 <= k <= number of distinct values"],
    [([4, 4, 9, 4, 9, 2], 2), ([7], 1)],
    top_k_case,
)
def top_k_frequent(nums, k):
    return sorted(x for x, _ in Counter(nums).most_common(k))


@problem(
    "Product of Array Except Self", "Medium", "nums:ints",
    "Given an integer array nums, return an array answer where answer[i] is the product of all elements of nums except nums[i]. Try to solve it without division. Every product fits in a 32-bit integer.",
    "the values of answer",
    ["2 <= nums.length <= 1000", "-30 <= nums[i] <= 30"],
    [([2, 5, 3, 4],), ([-1, 0, 6, 2],)],
    lambda k: (random.sample([random.choice([-1, 1]) for _ in range(size(k))] + [random.randint(-9, 9) for _ in range(6)], size(k) + 6),),
)
def product_except_self(nums):
    answer = [1] * len(nums)
    left = right = 1
    for i in range(len(nums)):
        answer[i] *= left
        left *= nums[i]
    for i in reversed(range(len(nums))):
        answer[i] *= right
        right *= nums[i]
    return answer


SOLVED = [[(r * 3 + r // 3 + c) % 9 + 1 for c in range(9)] for r in range(9)]


def sudoku_case(k):
    digits = random.sample(range(1, 10), 9)
    board = [[str(digits[v - 1]) if random.random() < 0.5 else "." for v in row] for row in SOLVED]
    if k % 2:
        board[random.randrange(9)][random.randrange(9)] = str(random.randint(1, 9))
    return (["".join(row) for row in board],)


@problem(
    "Valid Sudoku", "Medium", "board:chars",
    "Given a 9 x 9 Sudoku board, return true if the filled cells are valid. A board is valid when no row, column or 3 x 3 box contains the same digit twice. Empty cells are marked with '.'. The board does not have to be solvable.",
    "true or false",
    ["board is 9 x 9", "board[i][j] is a digit 1-9 or '.'"],
    [(["53..7....", "6..195...", ".98....6.", "8...6...3", "4..8.3..1", "7...2...6", ".6....28.", "...419..5", "....8..79"],),
     (["5.......5"] + ["........."] * 8,)],
    sudoku_case,
)
def valid_sudoku(board):
    seen = set()
    for r in range(9):
        for c in range(9):
            d = board[r][c]
            if d == ".":
                continue
            keys = {("row", r, d), ("col", c, d), ("box", r // 3, c // 3, d)}
            if keys & seen:
                return False
            seen |= keys
    return True


@problem(
    "Longest Consecutive Sequence", "Medium", "nums:ints",
    "Given an unsorted integer array nums, return the length of the longest run of consecutive integers. The numbers of the run can be anywhere in the array. Aim for O(n).",
    "the length of the longest run",
    ["1 <= nums.length <= 1000", "-10^9 <= nums[i] <= 10^9"],
    [([30, 4, 31, 5, 3, 90],), ([8, 8, 8],)],
    lambda k: (ints(k, -80, 80),),
)
def longest_consecutive(nums):
    values, best = set(nums), 0
    for x in values:
        if x - 1 not in values:
            end = x
            while end in values:
                end += 1
            best = max(best, end - x)
    return best


def majority_case(k):
    n = size(k)
    nums = [7] * (n // 2 + 1)
    nums += [random.randint(1, 20) for _ in range(n - len(nums))]
    random.shuffle(nums)
    shift = random.randint(-50, 50)
    return ([x + shift for x in nums],)


@problem(
    "Majority Element", "Easy", "nums:ints",
    "Given an array nums of size n, return the element that appears more than n / 2 times. Such an element always exists.",
    "the majority element",
    ["1 <= nums.length <= 1000", "-10^9 <= nums[i] <= 10^9"],
    [([6, 1, 6, 6, 2],), ([9],)],
    majority_case,
)
def majority_element(nums):
    return Counter(nums).most_common(1)[0][0]


@problem(
    "Sort Colors", "Medium", "nums:ints",
    "Given an array nums where each value is 0, 1 or 2, sort it. Try to do it in one pass without a library sort.",
    "the sorted values",
    ["1 <= nums.length <= 300", "nums[i] is 0, 1 or 2"],
    [([2, 1, 0, 0, 2],), ([1, 0],)],
    lambda k: (ints(k, 0, 2),),
)
def sort_colors(nums):
    return sorted(nums)


@problem(
    "Subarray Sum Equals K", "Medium", "nums:ints k:int",
    "Given an integer array nums and an integer k, return the number of contiguous subarrays whose sum is k.",
    "the number of subarrays",
    ["1 <= nums.length <= 1000", "-1000 <= nums[i] <= 1000", "-10^7 <= k <= 10^7"],
    [([2, 1, 3, -3, 3], 3), ([5, -5], 1)],
    lambda k: (ints(k, -5, 5), random.randint(-6, 6)),
)
def subarray_sum(nums, k):
    seen, total, answer = Counter([0]), 0, 0
    for x in nums:
        total += x
        answer += seen[total - k]
        seen[total] += 1
    return answer


@problem(
    "Rotate Array", "Medium", "nums:ints k:int",
    "Given an integer array nums, rotate it to the right by k steps.",
    "the rotated values",
    ["1 <= nums.length <= 1000", "-10^9 <= nums[i] <= 10^9", "0 <= k <= 10^5"],
    [([10, 20, 30, 40, 50], 2), ([1, 2], 3)],
    lambda k: (ints(k, -99, 99), random.randint(0, 300)),
)
def rotate_array(nums, k):
    k %= len(nums)
    return nums[len(nums) - k:] + nums[:len(nums) - k]
