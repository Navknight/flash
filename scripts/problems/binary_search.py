import bisect
import random

from .common import distinct, ints, problem, size


def rotated(k):
    nums = sorted(distinct(k, -300, 300))
    i = random.randrange(len(nums))
    return nums[i:] + nums[:i]


@problem(
    "Binary Search", "Easy", "nums:ints target:int",
    "Given an array nums of distinct integers sorted in increasing order, return the index of target, or -1 if it is not in nums. Aim for O(log n).",
    "the 0-based index or -1",
    ["1 <= nums.length <= 1000", "-10^4 <= nums[i], target <= 10^4"],
    [([-4, 1, 3, 8, 15], 8), ([2, 5], 3)],
    lambda k: (lambda nums: (nums, random.choice(nums + [random.randint(-300, 300)] * len(nums))))(sorted(distinct(k, -300, 300))),
)
def binary_search(nums, target):
    i = bisect.bisect_left(nums, target)
    return i if i < len(nums) and nums[i] == target else -1


def matrix_case(k):
    rows, cols = random.randint(1, 1 + k), random.randint(1, 1 + k)
    values = sorted(random.sample(range(-300, 300), rows * cols))
    target = random.choice(values) if random.random() < 0.5 else random.randint(-300, 300)
    return [values[r * cols:(r + 1) * cols] for r in range(rows)], target


@problem(
    "Search a 2D Matrix", "Medium", "matrix:grid target:int",
    "Each row of matrix is sorted in increasing order, and the first value of each row is greater than the last value of the row before it. Return true if target is in matrix.",
    "true or false",
    ["1 <= rows, columns <= 100", "-10^4 <= matrix[i][j], target <= 10^4"],
    [([[2, 4, 7], [9, 12, 15]], 12), ([[1], [6]], 5)],
    matrix_case,
)
def search_matrix(matrix, target):
    return any(target in row for row in matrix)


def koko_case(k):
    piles = ints(k, 1, 900)
    return piles, len(piles) + random.randint(0, 3 * len(piles))


@problem(
    "Koko Eating Bananas", "Medium", "piles:ints h:int",
    "There are n piles of bananas and the guards return in h hours. Every hour Koko picks one pile and eats up to k bananas from it. If the pile has fewer than k, she finishes it and waits for the next hour. Return the smallest k that lets her finish in time.",
    "the smallest k",
    ["1 <= piles.length <= 1000", "piles.length <= h <= 10^9", "1 <= piles[i] <= 10^9"],
    [([4, 9, 6], 5), ([10], 1)],
    koko_case,
)
def koko(piles, h):
    low, high = 1, max(piles)
    while low < high:
        mid = (low + high) // 2
        if sum((p + mid - 1) // mid for p in piles) <= h:
            high = mid
        else:
            low = mid + 1
    return low


@problem(
    "Find Minimum In Rotated Sorted Array", "Medium", "nums:ints",
    "An array of distinct integers sorted in increasing order was rotated some number of times to give nums. Return its smallest value. Aim for O(log n).",
    "the smallest value",
    ["1 <= nums.length <= 1000", "-5000 <= nums[i] <= 5000"],
    [([7, 9, 1, 3, 5],), ([2, 4],)],
    lambda k: (rotated(k),),
)
def find_min(nums):
    return min(nums)


def rotated_case(k):
    nums = rotated(k)
    return nums, random.choice(nums) if random.random() < 0.6 else random.randint(-300, 300)


@problem(
    "Search In Rotated Sorted Array", "Medium", "nums:ints target:int",
    "An array of distinct integers sorted in increasing order was rotated some number of times to give nums. Return the index of target, or -1 if it is not in nums. Aim for O(log n).",
    "the 0-based index or -1",
    ["1 <= nums.length <= 1000", "-10^4 <= nums[i], target <= 10^4"],
    [([6, 8, 0, 2, 4], 2), ([3, 1], 5)],
    rotated_case,
)
def search_rotated(nums, target):
    return nums.index(target) if target in nums else -1


def time_map_case(k):
    ops, time = [], 0
    for _ in range(size(k, 60) + 2):
        key = random.choice(["red", "blue", "green"])
        if random.random() < 0.5:
            time += random.randint(1, 5)
            ops.append(f"set {key} v{random.randint(1, 99)} {time}")
        else:
            ops.append(f"get {key} {random.randint(1, time + 5)}")
    return (ops + [f"get red {time + 1}"],)


@problem(
    "Time Based Key Value Store", "Medium", "ops:ops",
    "Design a store that keeps several values for one key at different times. 'set key value time' saves a value. 'get key time' returns the value that was set at the latest time not after the given time, or none. The times of the set operations are strictly increasing.",
    "the result of every get, one per line",
    ["1 <= ops.length <= 1000", "Keys and values contain only lowercase letters and digits.", "1 <= time <= 10^7"],
    [(["set cat milk 2", "get cat 3", "set cat fish 5", "get cat 5", "get cat 1"],), (["get dog 4"],)],
    time_map_case,
)
def time_map(ops):
    store, out = {}, []
    for op in ops:
        parts = op.split()
        if parts[0] == "set":
            store.setdefault(parts[1], []).append((int(parts[3]), parts[2]))
        else:
            found = [v for t, v in store.get(parts[1], []) if t <= int(parts[2])]
            out.append([found[-1] if found else "none"])
    return out


@problem(
    "Median of Two Sorted Arrays", "Hard", "nums1:ints nums2:ints",
    "Given two sorted arrays nums1 and nums2, return the median of all their values together. Aim for O(log(m + n)).",
    "the median with exactly one decimal place",
    ["0 <= m, n <= 1000", "1 <= m + n", "-10^6 <= nums1[i], nums2[i] <= 10^6"],
    [([2, 7], [4]), ([1, 5], [6, 10])],
    lambda k: (sorted(ints(k, -200, 200)), sorted(ints(random.randint(0, k), -200, 200)) if k % 4 else []),
)
def median_sorted(nums1, nums2):
    nums = sorted(nums1 + nums2)
    n = len(nums)
    return f"{(nums[(n - 1) // 2] + nums[n // 2]) / 2:.1f}"
