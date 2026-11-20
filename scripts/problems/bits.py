import random

from .common import ints, problem, size

MAX = 2**31 - 1


def single_case(k):
    values = random.sample(range(-300, 300), size(k, 60))
    nums = values + values[1:]
    random.shuffle(nums)
    return (nums,)


@problem(
    "Single Number", "Easy", "nums:ints",
    "Every value in nums appears exactly twice, except for one that appears once. Return that one. Try to use O(1) extra space.",
    "the single value",
    ["1 <= nums.length <= 1000", "-30000 <= nums[i] <= 30000"],
    [([5, 3, 5],), ([8],)],
    single_case,
)
def single_number(nums):
    x = 0
    for n in nums:
        x ^= n
    return x


@problem(
    "Number of 1 Bits", "Easy", "n:int",
    "Given a positive integer n, return the number of 1 bits in its binary form.",
    "the number of 1 bits",
    ["1 <= n <= 2^31 - 1"],
    [(13,), (64,)],
    lambda k: (random.randint(1, 2 ** (3 * k + 4) - 1),),
)
def hamming_weight(n):
    return bin(n).count("1")


@problem(
    "Counting Bits", "Easy", "n:int",
    "Given an integer n, return the number of 1 bits of every integer from 0 to n.",
    "n + 1 values",
    ["0 <= n <= 1000"],
    [(4,), (0,)],
    lambda k: (random.randint(0, 20 + 60 * k),),
)
def counting_bits(n):
    return [bin(i).count("1") for i in range(n + 1)]


@problem(
    "Reverse Bits", "Easy", "n:int",
    "Given a 32-bit unsigned integer n, reverse its bits and return the result as an unsigned integer.",
    "the reversed value",
    ["0 <= n <= 2^32 - 1"],
    [(6,), (1,)],
    lambda k: (random.randint(0, 2**32 - 1),),
)
def reverse_bits(n):
    return int(f"{n:032b}"[::-1], 2)


def missing_case(k):
    nums = list(range(size(k) + 1))
    nums.remove(random.choice(nums))
    random.shuffle(nums)
    return (nums,)


@problem(
    "Missing Number", "Easy", "nums:ints",
    "nums has n distinct values from the range 0 to n. Return the only value of the range that is missing.",
    "the missing value",
    ["1 <= n <= 1000"],
    [([3, 0, 1],), ([0],)],
    missing_case,
)
def missing_number(nums):
    return sum(range(len(nums) + 1)) - sum(nums)


@problem(
    "Sum of Two Integers", "Medium", "a:int b:int",
    "Given two integers a and b, return their sum without using the operators + and -.",
    "the sum",
    ["-1000 <= a, b <= 1000"],
    [(7, 9), (-4, 6)],
    lambda k: (random.randint(-1000, 1000), random.randint(-1000, 1000)),
)
def get_sum(a, b):
    return a + b


@problem(
    "Reverse Integer", "Medium", "x:int",
    "Given a 32-bit signed integer x, return x with its digits reversed, or 0 if the result does not fit in a 32-bit signed integer.",
    "the reversed value",
    ["-2^31 <= x <= 2^31 - 1"],
    [(-380,), (1999999999,)],
    lambda k: (random.choice([-1, 1]) * random.randint(0, min(MAX, 10 ** (k + 1))),),
)
def reverse_integer(x):
    y = int(str(abs(x))[::-1])
    y = -y if x < 0 else y
    return y if -MAX - 1 <= y <= MAX else 0
