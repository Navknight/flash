import itertools
import random

from .common import problem, word

KEYS = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}


def all_subsets(nums):
    nums = sorted(nums)
    found = {c for n in range(1, len(nums) + 1) for c in itertools.combinations(nums, n)}
    return [list(c) for c in sorted(found)]


def small(k, low, high, most=6):
    return [random.randint(low, high) for _ in range(random.randint(1, min(k + 1, most)))]


def small_distinct(k, low, high, most=6):
    return random.sample(range(low, high + 1), random.randint(1, min(k + 1, most)))


def totals(nums, target):
    out = []

    def go(i, left, path):
        if left == 0:
            out.append(path)
        for j in range(i, len(nums)):
            if nums[j] <= left:
                go(j, left - nums[j], path + [nums[j]])

    go(0, target, [])
    return out


@problem(
    "Subsets", "Medium", "nums:ints",
    "Given an array nums of distinct integers, return all of its non-empty subsets.",
    "one subset per line, each in increasing order, subsets sorted",
    ["1 <= nums.length <= 6", "-10 <= nums[i] <= 10"],
    [([4, 1, 7],), ([0],)],
    lambda k: (small_distinct(k, -10, 10),),
)
def subsets(nums):
    return all_subsets(nums)


def combination_case(k):
    while True:
        nums = random.sample(range(2, 20), random.randint(1, min(6, 1 + k)))
        target = random.randint(2, 8 + 2 * k)
        if len(totals(sorted(nums), target)) <= 60:
            return nums, target


@problem(
    "Combination Sum", "Medium", "nums:ints target:int",
    "Given an array nums of distinct integers and an integer target, return all combinations of nums that add up to target. The same number may be used any number of times.",
    "one combination per line, each in non-decreasing order, combinations sorted, or none",
    ["1 <= nums.length <= 20", "2 <= nums[i] <= 40", "1 <= target <= 40"],
    [([2, 5, 3], 8), ([4], 6)],
    combination_case,
)
def combination_sum(nums, target):
    return totals(sorted(nums), target)


@problem(
    "Permutations", "Medium", "nums:ints",
    "Given an array nums of distinct integers, return all of its permutations.",
    "one permutation per line, sorted",
    ["1 <= nums.length <= 5", "-10 <= nums[i] <= 10"],
    [([2, 5, 1],), ([8],)],
    lambda k: (small_distinct(k, -10, 10, 5),),
)
def permutations(nums):
    return [list(p) for p in itertools.permutations(sorted(nums))]


@problem(
    "Subsets II", "Medium", "nums:ints",
    "Given an integer array nums that may contain duplicates, return all of its distinct non-empty subsets.",
    "one subset per line, each in non-decreasing order, subsets sorted",
    ["1 <= nums.length <= 6", "-10 <= nums[i] <= 10"],
    [([3, 1, 3],), ([5],)],
    lambda k: (small(k, -2, 3),),
)
def subsets_ii(nums):
    return all_subsets(nums)


@problem(
    "Combination Sum II", "Medium", "candidates:ints target:int",
    "Given an array candidates and an integer target, return all distinct combinations that add up to target. Each element may be used at most once, but the array can contain duplicates.",
    "one combination per line, each in non-decreasing order, combinations sorted, or none",
    ["1 <= candidates.length <= 12", "1 <= candidates[i] <= 50", "1 <= target <= 30"],
    [([4, 1, 3, 1, 2], 5), ([6], 2)],
    lambda k: (small(k, 1, 9, 10) + [2], random.randint(2, 8 + k)),
)
def combination_sum_ii(candidates, target):
    return [c for c in all_subsets(candidates) if sum(c) == target]


@problem(
    "Palindrome Partitioning", "Medium", "s:str",
    "Given a string s, split it into pieces so that every piece is a palindrome. Return all the ways to do it.",
    "one split per line with the pieces separated by spaces, splits sorted as lists of strings",
    ["1 <= s.length <= 9", "s contains only lowercase English letters."],
    [("noon",), ("ab",)],
    lambda k: (word(random.randint(1, min(8, 2 + k)), "ab" if k % 2 else "abc"),),
)
def palindrome_partition(s):
    out = []

    def go(i, path):
        if i == len(s):
            out.append(path)
        for j in range(i + 1, len(s) + 1):
            if s[i:j] == s[i:j][::-1]:
                go(j, path + [s[i:j]])

    go(0, [])
    return sorted(out)


@problem(
    "Letter Combinations of a Phone Number", "Medium", "digits:str",
    "Given a string of digits from 2 to 9, return all letter combinations it could stand for on a phone keypad: 2 abc, 3 def, 4 ghi, 5 jkl, 6 mno, 7 pqrs, 8 tuv, 9 wxyz.",
    "one combination per line, sorted",
    ["1 <= digits.length <= 4"],
    [("34",), ("8",)],
    lambda k: (word(random.randint(1, 4), "23456789"),),
)
def letter_combinations(digits):
    return [["".join(c)] for c in itertools.product(*(KEYS[d] for d in digits))]


@problem(
    "N Queens", "Hard", "n:int",
    "Place n queens on an n x n board so that no two share a row, column or diagonal. Return all solutions. Write a solution as n numbers, where the ith number is the column (from 0) of the queen in row i.",
    "one solution per line, sorted, or none",
    ["1 <= n <= 7"],
    [(4,), (1,)],
    lambda k: (random.randint(1, 7),),
)
def n_queens(n):
    out = []

    def go(cols):
        row = len(cols)
        if row == n:
            out.append(cols)
            return
        for c in range(n):
            if all(c != d and abs(c - d) != row - r for r, d in enumerate(cols)):
                go(cols + [c])

    go([])
    return out
