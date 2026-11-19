import random

from .common import ints, problem, size, word


@problem(
    "Climbing Stairs", "Easy", "n:int",
    "You climb a staircase of n steps, taking 1 or 2 steps at a time. Return the number of different ways to reach the top.",
    "the number of ways",
    ["1 <= n <= 45"],
    [(4,), (1,)],
    lambda k: (random.randint(1, 45),),
)
def climb(n):
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a + b
    return a


@problem(
    "Min Cost Climbing Stairs", "Easy", "cost:ints",
    "cost[i] is the price of stepping on stair i. After paying, you can climb one or two stairs. You may start on stair 0 or stair 1. Return the least cost to get past the last stair.",
    "the least cost",
    ["2 <= cost.length <= 1000", "0 <= cost[i] <= 999"],
    [([8, 3, 10, 2],), ([5, 9],)],
    lambda k: (ints(k, 0, 99) + [random.randint(0, 99)],),
)
def min_cost_stairs(cost):
    a = b = 0
    for c in cost:
        a, b = b, min(a, b) + c
    return min(a, b)


def rob(nums):
    a = b = 0
    for x in nums:
        a, b = b, max(b, a + x)
    return b


@problem(
    "House Robber", "Medium", "nums:ints",
    "nums[i] is the money in house i along a street. You cannot rob two neighbouring houses. Return the most money you can take.",
    "the most money",
    ["1 <= nums.length <= 1000", "0 <= nums[i] <= 400"],
    [([6, 2, 3, 9, 4],), ([7],)],
    lambda k: (ints(k, 0, 400),),
)
def house_robber(nums):
    return rob(nums)


@problem(
    "House Robber II", "Medium", "nums:ints",
    "nums[i] is the money in house i around a circle, so the first and last houses are neighbours. You cannot rob two neighbouring houses. Return the most money you can take.",
    "the most money",
    ["1 <= nums.length <= 1000", "0 <= nums[i] <= 1000"],
    [([5, 8, 5],), ([4, 1, 6, 2],)],
    lambda k: (ints(k, 0, 400),),
)
def house_robber_ii(nums):
    return max(nums[0], rob(nums[1:]), rob(nums[:-1]))


@problem(
    "Longest Palindromic Substring", "Medium", "s:str",
    "Given a string s, return its longest palindromic substring. If several have the same length, return the leftmost.",
    "the substring",
    ["1 <= s.length <= 1000", "s contains letters and digits."],
    [("xracecarz",), ("abcd",)],
    lambda k: (word(size(k), "ab" if k % 2 else "abc"),),
)
def longest_palindrome(s):
    for n in range(len(s), 0, -1):
        for i in range(len(s) - n + 1):
            if s[i:i + n] == s[i:i + n][::-1]:
                return s[i:i + n]


@problem(
    "Palindromic Substrings", "Medium", "s:str",
    "Given a string s, return how many of its substrings are palindromes. Substrings at different positions count separately.",
    "the number of palindromes",
    ["1 <= s.length <= 1000", "s contains only lowercase English letters."],
    [("level",), ("aaa",)],
    lambda k: (word(size(k), "ab" if k % 2 else "abc"),),
)
def count_palindromes(s):
    return sum(s[i:j] == s[i:j][::-1] for i in range(len(s)) for j in range(i + 1, len(s) + 1))


@problem(
    "Decode Ways", "Medium", "s:str",
    "Letters are encoded as numbers: A is 1, B is 2, up to Z is 26. Given a string of digits s, return the number of ways to decode it. Codes with leading zeros such as 06 are not valid. The answer fits in a 32-bit integer.",
    "the number of ways",
    ["1 <= s.length <= 100"],
    [("1225",), ("30",)],
    lambda k: (word(size(k, 30), "1234567890" if k % 3 == 0 else "1112223456"),),
)
def decode_ways(s):
    ways = [1] + [0] * len(s)
    for i in range(1, len(s) + 1):
        if s[i - 1] != "0":
            ways[i] += ways[i - 1]
        if i > 1 and 10 <= int(s[i - 2:i]) <= 26:
            ways[i] += ways[i - 2]
    return ways[-1]


@problem(
    "Coin Change", "Medium", "coins:ints amount:int",
    "Given coin values coins and an integer amount, return the fewest coins that add up to amount, or -1 if it is impossible. You have as many of each coin as you need.",
    "the number of coins or -1",
    ["1 <= coins.length <= 12", "1 <= coins[i] <= 10^4", "0 <= amount <= 10^4"],
    [([2, 5, 9], 13), ([4], 7)],
    lambda k: (random.sample(range(2, 40), random.randint(1, 5)), random.randint(0, 30 + 40 * k)),
)
def coin_change(coins, amount):
    best = [0] + [10**9] * amount
    for a in range(1, amount + 1):
        best[a] = min((best[a - c] + 1 for c in coins if c <= a), default=10**9)
    return best[amount] if best[amount] < 10**9 else -1


@problem(
    "Maximum Product Subarray", "Medium", "nums:ints",
    "Given an integer array nums, return the largest product of a non-empty contiguous subarray. Every product fits in a 32-bit integer.",
    "the largest product",
    ["1 <= nums.length <= 1000", "-10 <= nums[i] <= 10"],
    [([3, -2, -4, 1],), ([-5],)],
    lambda k: ([random.choice([-1, 1, 1, -1, 0, 2, -2, 3]) if i % 6 == 0 else random.choice([1, -1]) for i in range(size(k))],),
)
def max_product(nums):
    best = low = high = nums[0]
    for x in nums[1:]:
        low, high = min(x, low * x, high * x), max(x, low * x, high * x)
        best = max(best, high)
    return best


def word_break_case(k):
    words = sorted({word(random.randint(1, 4), "abc") for _ in range(2 + k)})
    s = "".join(random.choice(words) for _ in range(random.randint(1, 3 + 2 * k)))
    if random.random() < 0.4:
        i = random.randrange(len(s))
        s = s[:i] + random.choice("abcd") + s[i + 1:]
    return s, words


@problem(
    "Word Break", "Medium", "s:str wordDict:strs",
    "Given a string s and a list of words wordDict, return true if s can be split into words from wordDict. A word may be used several times.",
    "true or false",
    ["1 <= s.length <= 300", "1 <= wordDict.length <= 500", "1 <= wordDict[i].length <= 20"],
    [("flashcards", ["flash", "card", "cards"]), ("rooms", ["room"])],
    word_break_case,
)
def word_break(s, wordDict):
    ok = [True] + [False] * len(s)
    for i in range(len(s)):
        for w in wordDict:
            if ok[i] and s.startswith(w, i):
                ok[i + len(w)] = True
    return ok[-1]


@problem(
    "Longest Increasing Subsequence", "Medium", "nums:ints",
    "Given an integer array nums, return the length of its longest strictly increasing subsequence.",
    "the length",
    ["1 <= nums.length <= 1000", "-10^4 <= nums[i] <= 10^4"],
    [([4, 1, 6, 2, 8, 3],), ([5, 5],)],
    lambda k: (ints(k, -99, 99),),
)
def lis(nums):
    best = []
    for i, x in enumerate(nums):
        best.append(1 + max((best[j] for j in range(i) if nums[j] < x), default=0))
    return max(best)


@problem(
    "Partition Equal Subset Sum", "Medium", "nums:ints",
    "Given an array nums of positive integers, return true if it can be split into two groups with the same sum.",
    "true or false",
    ["1 <= nums.length <= 200", "1 <= nums[i] <= 100"],
    [([2, 6, 5, 3],), ([1, 4],)],
    lambda k: (ints(k, 1, 60) if k > 3 else [random.randint(1, 8) for _ in range(3 + k)],),
)
def can_partition(nums):
    sums = {0}
    for x in nums:
        sums |= {s + x for s in sums}
    return sum(nums) % 2 == 0 and sum(nums) // 2 in sums
