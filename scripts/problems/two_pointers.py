import random

from .common import ints, problem, size, word


def palindrome_case(k):
    half = "".join(random.choice("abcXYZ019") for _ in range(size(k, 60)))
    s = half + half[::-1]
    if random.random() < 0.4:
        i = random.randrange(len(s))
        s = s[:i] + "q" + s[i + 1:]
    return ("".join(c + random.choice(["", "", "", ", ", " ", "-"]) for c in s).strip(),)


@problem(
    "Valid Palindrome", "Easy", "s:str",
    "Given a string s, return true if it reads the same forwards and backwards after ignoring upper/lower case and every character that is not a letter or a digit.",
    "true or false",
    ["1 <= s.length <= 1000", "s contains printable ASCII characters."],
    [("Never odd, or even!",), ("flash cards",)],
    palindrome_case,
)
def valid_palindrome(s):
    t = [c.lower() for c in s if c.isalnum()]
    return t == t[::-1]


def sorted_pair_case(k):
    while True:
        nums = sorted(random.randint(-400, 400) for _ in range(max(2, size(k))))
        i, j = random.sample(range(len(nums)), 2)
        target = nums[i] + nums[j]
        if sum(nums[a] + nums[b] == target for a in range(len(nums)) for b in range(a)) == 1:
            return nums, target


@problem(
    "Two Sum II Input Array Is Sorted", "Medium", "numbers:ints target:int",
    "Given an array numbers sorted in non-decreasing order, find the two numbers that add up to target. Exactly one such pair exists. Try to use O(1) extra space.",
    "the two 1-based positions, smaller first",
    ["2 <= numbers.length <= 1000", "-1000 <= numbers[i], target <= 1000"],
    [([1, 4, 6, 11], 10), ([-3, 0, 8], 5)],
    sorted_pair_case,
)
def two_sum_sorted(numbers, target):
    i, j = 0, len(numbers) - 1
    while numbers[i] + numbers[j] != target:
        if numbers[i] + numbers[j] < target:
            i += 1
        else:
            j -= 1
    return [i + 1, j + 1]


@problem(
    "3Sum", "Medium", "nums:ints",
    "Given an integer array nums, return all distinct triplets of values taken from three different indices that sum to 0.",
    "one triplet per line, each in increasing order, triplets sorted, or none",
    ["3 <= nums.length <= 300", "-10^5 <= nums[i] <= 10^5"],
    [([2, -3, 1, 0, -1, 3],), ([1, 2, 4],)],
    lambda k: (ints(k, -15, 15, 60) + ints(2, -3, 3),),
)
def three_sum(nums):
    nums.sort()
    found = set()
    for i in range(len(nums)):
        lo, hi = i + 1, len(nums) - 1
        while lo < hi:
            total = nums[i] + nums[lo] + nums[hi]
            if total == 0:
                found.add((nums[i], nums[lo], nums[hi]))
            if total < 0:
                lo += 1
            else:
                hi -= 1
    return [list(t) for t in sorted(found)]


@problem(
    "Container With Most Water", "Medium", "height:ints",
    "Given an array height where height[i] is the height of a vertical line at x = i, pick two lines that hold the most water between them and the x-axis. Return that amount.",
    "the largest area",
    ["2 <= height.length <= 1000", "0 <= height[i] <= 10^4"],
    [([3, 9, 4, 7, 2],), ([5, 5],)],
    lambda k: (ints(k, 0, 200) + [random.randint(0, 50)],),
)
def max_area(height):
    i, j, best = 0, len(height) - 1, 0
    while i < j:
        best = max(best, (j - i) * min(height[i], height[j]))
        if height[i] < height[j]:
            i += 1
        else:
            j -= 1
    return best


@problem(
    "Trapping Rain Water", "Hard", "height:ints",
    "Given an array height describing walls of width 1, return how many units of rain water stay trapped between them.",
    "the trapped water",
    ["1 <= height.length <= 1000", "0 <= height[i] <= 10^5"],
    [([3, 0, 1, 2, 0, 4],), ([1, 2, 3],)],
    lambda k: (ints(k, 0, 30),),
)
def trap(height):
    total = 0
    for i, h in enumerate(height):
        total += min(max(height[:i + 1]), max(height[i:])) - h
    return total
