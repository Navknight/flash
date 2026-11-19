import functools
import random
import re

from .common import grid, ints, problem, size, word


@problem(
    "Unique Paths", "Medium", "m:int n:int",
    "A robot starts in the top left cell of an m x n grid and can only move right or down. Return the number of different paths to the bottom right cell. The answer is at most 2 * 10^9.",
    "the number of paths",
    ["1 <= m, n <= 100"],
    [(3, 4), (1, 5)],
    lambda k: (random.randint(1, 4 + k), random.randint(1, 4 + k)),
)
def unique_paths(m, n):
    row = [1] * n
    for _ in range(m - 1):
        for c in range(1, n):
            row[c] += row[c - 1]
    return row[-1]


@problem(
    "Longest Common Subsequence", "Medium", "text1:str text2:str",
    "Given two strings text1 and text2, return the length of their longest common subsequence, or 0 if they have none.",
    "the length",
    ["1 <= text1.length, text2.length <= 1000", "Both contain only lowercase English letters."],
    [("planet", "plate"), ("abc", "xyz")],
    lambda k: (word(size(k), "abcd"), word(size(random.randint(0, 9)), "abcd")),
)
def lcs(text1, text2):
    row = [0] * (len(text2) + 1)
    for a in text1:
        new = [0]
        for j, b in enumerate(text2):
            new.append(row[j] + 1 if a == b else max(row[j + 1], new[j]))
        row = new
    return row[-1]


@problem(
    "Best Time to Buy And Sell Stock With Cooldown", "Medium", "prices:ints",
    "prices[i] is the price of a stock on day i. You may buy and sell as often as you like, holding at most one share at a time. After you sell, you cannot buy on the next day. Return the best total profit.",
    "the best profit",
    ["1 <= prices.length <= 1000", "0 <= prices[i] <= 1000"],
    [([2, 5, 1, 4, 8],), ([9, 3],)],
    lambda k: (ints(k, 0, 200),),
)
def cooldown(prices):
    hold, sold, free = -10**9, -10**9, 0
    for p in prices:
        hold, sold, free = max(hold, free - p), hold + p, max(free, sold)
    return max(sold, free)


@problem(
    "Coin Change II", "Medium", "amount:int coins:ints",
    "Given coin values coins and an integer amount, return the number of combinations of coins that add up to amount. You have as many of each coin as you need. The answer fits in a 32-bit integer.",
    "the number of combinations",
    ["0 <= amount <= 1000", "1 <= coins.length <= 20", "All coin values are distinct."],
    [(6, [1, 2, 5]), (3, [2])],
    lambda k: (random.randint(0, 10 + 15 * k), random.sample(range(1, 15), random.randint(1, 5))),
)
def coin_change_ii(amount, coins):
    ways = [1] + [0] * amount
    for c in coins:
        for a in range(c, amount + 1):
            ways[a] += ways[a - c]
    return ways[amount]


@problem(
    "Target Sum", "Medium", "nums:ints target:int",
    "Put a + or a - in front of every value in nums and add everything up. Return the number of ways to reach target.",
    "the number of ways",
    ["1 <= nums.length <= 20", "0 <= nums[i] <= 100", "-1000 <= target <= 1000"],
    [([2, 1, 3, 2], 2), ([5], 4)],
    lambda k: ([random.randint(0, 6) for _ in range(1 + 2 * k)], random.randint(-8, 8)),
)
def target_sum(nums, target):
    ways = {0: 1}
    for x in nums:
        new = {}
        for s, n in ways.items():
            new[s + x] = new.get(s + x, 0) + n
            new[s - x] = new.get(s - x, 0) + n
        ways = new
    return ways.get(target, 0)


def interleave_case(k):
    a, b = word(random.randint(1, 2 + 5 * k), "abc"), word(random.randint(1, 2 + 5 * k), "abc")
    i, j, s = 0, 0, ""
    while i < len(a) or j < len(b):
        if j == len(b) or (i < len(a) and random.random() < 0.5):
            s, i = s + a[i], i + 1
        else:
            s, j = s + b[j], j + 1
    if random.random() < 0.4:
        s = "".join(random.sample(s, len(s)))
    return a, b, s


@problem(
    "Interleaving String", "Medium", "s1:str s2:str s3:str",
    "Given strings s1, s2 and s3, return true if s3 can be formed by mixing s1 and s2 while keeping the letters of each in order.",
    "true or false",
    ["1 <= s1.length, s2.length <= 100", "1 <= s3.length <= 200"],
    [("ace", "bd", "abcde"), ("ab", "cd", "acdbx")],
    interleave_case,
)
def interleaving(s1, s2, s3):
    if len(s1) + len(s2) != len(s3):
        return False
    reach = {(0, 0)}
    for c in s3:
        reach = {(i + 1, j) for i, j in reach if s1[i:i + 1] == c} | {(i, j + 1) for i, j in reach if s2[j:j + 1] == c}
    return bool(reach)


@problem(
    "Longest Increasing Path In a Matrix", "Hard", "matrix:grid",
    "Given a matrix of integers, return the length of the longest strictly increasing path. You can move up, down, left and right.",
    "the length",
    ["1 <= rows, columns <= 100", "0 <= matrix[i][j] <= 10^6"],
    [([[7, 8, 1], [6, 2, 3], [5, 4, 9]],), ([[2, 2]],)],
    lambda k: (grid(k, 0, 40),),
)
def longest_path(matrix):
    @functools.cache
    def go(r, c):
        best = 0
        for a, b in ((r, c + 1), (r + 1, c), (r, c - 1), (r - 1, c)):
            if 0 <= a < len(matrix) and 0 <= b < len(matrix[0]) and matrix[a][b] > matrix[r][c]:
                best = max(best, go(a, b))
        return best + 1

    return max(go(r, c) for r in range(len(matrix)) for c in range(len(matrix[0])))


@problem(
    "Distinct Subsequences", "Hard", "s:str t:str",
    "Given two strings s and t, return the number of different subsequences of s that equal t. The answer fits in a 32-bit integer.",
    "the number of subsequences",
    ["1 <= s.length, t.length <= 1000", "Both contain only letters."],
    [("decks", "dks"), ("aaa", "aa")],
    lambda k: (word(size(k, 30), "abc"), word(random.randint(1, 3 + k // 3), "abc")),
)
def distinct_subsequences(s, t):
    ways = [1] + [0] * len(t)
    for c in s:
        for j in reversed(range(len(t))):
            if t[j] == c:
                ways[j + 1] += ways[j]
    return ways[-1]


@problem(
    "Edit Distance", "Medium", "word1:str word2:str",
    "Given two strings word1 and word2, return the least number of operations that turn word1 into word2. An operation inserts, deletes or replaces one character.",
    "the number of operations",
    ["1 <= word1.length, word2.length <= 500", "Both contain only lowercase English letters."],
    [("flask", "flash"), ("ab", "xyz")],
    lambda k: (word(size(k), "abcd"), word(size(random.randint(0, 9)), "abcd")),
)
def edit_distance(word1, word2):
    row = list(range(len(word2) + 1))
    for i, a in enumerate(word1, 1):
        new = [i]
        for j, b in enumerate(word2):
            new.append(min(row[j] + (a != b), row[j + 1] + 1, new[j] + 1))
        row = new
    return row[-1]


@problem(
    "Burst Balloons", "Hard", "nums:ints",
    "nums[i] is the number on balloon i. Bursting a balloon earns left * number * right coins, where left and right are the numbers on its current neighbours, or 1 if there is none. Return the most coins you can earn by bursting all balloons.",
    "the most coins",
    ["1 <= nums.length <= 100", "0 <= nums[i] <= 100"],
    [([4, 2, 6],), ([7],)],
    lambda k: (ints(k, 0, 30, 40),),
)
def burst(nums):
    nums = [1] + nums + [1]

    @functools.cache
    def go(i, j):
        return max((go(i, m) + nums[i] * nums[m] * nums[j] + go(m, j) for m in range(i + 1, j)), default=0)

    return go(0, len(nums) - 1)


def regex_case(k):
    s = word(random.randint(1, 2 + 2 * k), "ab")
    p = ""
    for c in s:
        if not (p.endswith(c + "*") and random.random() < 0.8):
            p += random.choice([c, c, ".", c + "*"])
    if random.random() < 0.4:
        i = random.randrange(len(p))
        p = p[:i] + random.choice("abc") + p[i + 1:]
    p = p[:20]
    return (s, p) if "**" not in p and p[0] != "*" else (s, ".*")


@problem(
    "Regular Expression Matching", "Hard", "s:str p:str",
    "Given a string s and a pattern p, return true if p matches all of s. In the pattern, '.' matches any one character and '*' matches zero or more of the character before it.",
    "true or false",
    ["1 <= s.length, p.length <= 20", "s contains only lowercase English letters.", "Every '*' follows a letter or '.'."],
    [("cards", "ca.*s"), ("ab", "a*")],
    regex_case,
)
def regex(s, p):
    return re.fullmatch(p, s) is not None
