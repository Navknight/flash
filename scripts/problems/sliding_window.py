import random
from collections import Counter

from .common import ints, problem, size, word


@problem(
    "Best Time to Buy And Sell Stock", "Easy", "prices:ints",
    "Given an array prices where prices[i] is the price of a stock on day i, pick one day to buy and a later day to sell. Return the best profit, or 0 if no profit is possible.",
    "the best profit",
    ["1 <= prices.length <= 1000", "0 <= prices[i] <= 10^4"],
    [([8, 2, 6, 1, 9],), ([7, 5, 3],)],
    lambda k: (ints(k, 0, 500),),
)
def max_profit(prices):
    low, best = prices[0], 0
    for p in prices:
        low = min(low, p)
        best = max(best, p - low)
    return best


@problem(
    "Longest Substring Without Repeating Characters", "Medium", "s:str",
    "Given a string s, return the length of the longest substring with no repeated character.",
    "the length",
    ["1 <= s.length <= 1000", "s contains letters and digits."],
    [("flashcards",), ("zzzz",)],
    lambda k: (word(size(k), "abcdefgh123"),),
)
def longest_substring(s):
    last, start, best = {}, 0, 0
    for i, c in enumerate(s):
        start = max(start, last.get(c, -1) + 1)
        last[c] = i
        best = max(best, i - start + 1)
    return best


@problem(
    "Longest Repeating Character Replacement", "Medium", "s:str k:int",
    "Given a string s and an integer k, you may change at most k characters of s to any other uppercase letter. Return the length of the longest substring of equal letters you can get.",
    "the length",
    ["1 <= s.length <= 1000", "s contains only uppercase English letters.", "0 <= k <= s.length"],
    [("ABBCB", 1), ("XYZ", 0)],
    lambda k: (word(size(k), "ABC"), random.randint(0, min(size(k), 8))),
)
def character_replacement(s, k):
    best = 0
    for c in set(s):
        start = other = 0
        for end in range(len(s)):
            other += s[end] != c
            while other > k:
                other -= s[start] != c
                start += 1
            best = max(best, end - start + 1)
    return best


@problem(
    "Permutation In String", "Medium", "s1:str s2:str",
    "Given two strings s1 and s2, return true if some permutation of s1 is a substring of s2.",
    "true or false",
    ["1 <= s1.length, s2.length <= 1000", "s1 and s2 contain only lowercase English letters."],
    [("ace", "xxcaey"), ("ab", "acb")],
    lambda k: (word(random.randint(1, 2 + k), "abc"), word(size(k), "abc")),
)
def check_inclusion(s1, s2):
    want = Counter(s1)
    return any(Counter(s2[i:i + len(s1)]) == want for i in range(len(s2) - len(s1) + 1))


@problem(
    "Minimum Window Substring", "Hard", "s:str t:str",
    "Given two strings s and t, return the shortest substring of s that contains every character of t, counting duplicates. If several have the same length, return the leftmost.",
    "the substring, or none",
    ["1 <= s.length, t.length <= 1000", "s and t contain letters."],
    [("xabcxbca", "cab"), ("flash", "zz")],
    lambda k: (word(size(k), "abcde"), word(random.randint(1, 1 + k // 2), "abcde")),
)
def min_window(s, t):
    need, missing = Counter(t), len(t)
    best, start = "", 0
    for end, c in enumerate(s):
        missing -= need[c] > 0
        need[c] -= 1
        while missing == 0:
            if not best or end - start + 1 < len(best):
                best = s[start:end + 1]
            need[s[start]] += 1
            missing += need[s[start]] > 0
            start += 1
    return best or "none"


def window_case(k):
    nums = ints(k, -100, 100)
    return nums, random.randint(1, len(nums))


@problem(
    "Sliding Window Maximum", "Hard", "nums:ints k:int",
    "Given an integer array nums and a window size k, the window slides from the left end to the right end one step at a time. Return the maximum of every window.",
    "the maximums from left to right",
    ["1 <= nums.length <= 1000", "-10^4 <= nums[i] <= 10^4", "1 <= k <= nums.length"],
    [([4, 1, 6, 2, 2, 9], 3), ([5], 1)],
    window_case,
)
def max_sliding_window(nums, k):
    return [max(nums[i:i + k]) for i in range(len(nums) - k + 1)]
