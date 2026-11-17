import random
from collections import OrderedDict

from .common import ints, problem, size


@problem(
    "Reverse Linked List", "Easy", "head:ints",
    "Given the values of a singly linked list from head to tail, reverse the list.",
    "the values of the reversed list",
    ["1 <= length of the list <= 1000", "-5000 <= node value <= 5000"],
    [([3, 8, 1],), ([4],)],
    lambda k: (ints(k, -99, 99),),
)
def reverse_list(head):
    return head[::-1]


@problem(
    "Merge Two Sorted Lists", "Easy", "list1:ints list2:ints",
    "Given the values of two sorted linked lists, merge them into one sorted list. Either list may be empty.",
    "the values of the merged list, or none",
    ["0 <= length of each list <= 1000", "-100 <= node value <= 100"],
    [([1, 4, 6], [2, 4]), ([], [5])],
    lambda k: (sorted(ints(k, -100, 100)), sorted(ints(random.randint(0, 9), -100, 100)) if k else []),
)
def merge_two_lists(list1, list2):
    return sorted(list1 + list2)


@problem(
    "Reorder List", "Medium", "head:ints",
    "Given the values L0, L1, ..., Ln of a linked list, reorder it to L0, Ln, L1, Ln-1, L2, Ln-2 and so on.",
    "the values of the reordered list",
    ["1 <= length of the list <= 1000", "1 <= node value <= 1000"],
    [([1, 2, 3, 4, 5],), ([7, 9],)],
    lambda k: (ints(k, 1, 999),),
)
def reorder_list(head):
    out, i, j = [], 0, len(head) - 1
    while i < j:
        out += [head[i], head[j]]
        i, j = i + 1, j - 1
    return out + [head[i]] if i == j else out


def remove_case(k):
    head = ints(k, 0, 100)
    return head, random.randint(1, len(head))


@problem(
    "Remove Nth Node From End of List", "Medium", "head:ints n:int",
    "Given the values of a linked list, remove the nth node counted from the end. Try to do it in one pass.",
    "the values of the remaining list, or none",
    ["1 <= n <= length of the list <= 1000", "0 <= node value <= 100"],
    [([6, 2, 9, 4], 2), ([1], 1)],
    remove_case,
)
def remove_nth(head, n):
    i = len(head) - n
    return head[:i] + head[i + 1:]


def number(k):
    digits = ints(k, 0, 9, 60)
    if len(digits) > 1:
        digits[-1] = random.randint(1, 9)
    return digits


@problem(
    "Add Two Numbers", "Medium", "l1:ints l2:ints",
    "Two non-negative integers are stored as linked lists with the digits in reverse order. Add them and return the sum in the same form.",
    "the digits of the sum in reverse order",
    ["1 <= length of each list <= 100", "0 <= digit <= 9", "There are no leading zeros except the number 0."],
    [([7, 5, 1], [6, 4]), ([0], [0])],
    lambda k: (number(k), number(random.randint(0, k))),
)
def add_two_numbers(l1, l2):
    a = int("".join(map(str, l1[::-1])))
    b = int("".join(map(str, l2[::-1])))
    return [int(d) for d in str(a + b)[::-1]]


def cycle_case(k):
    n = size(k)
    nums = [random.randint(-1, n - 1) for _ in range(n)]
    if k % 2:
        order = random.sample(range(n), n)
        for a, b in zip(order, order[1:] + [-1]):
            nums[a] = b
    return (nums,)


@problem(
    "Linked List Cycle", "Easy", "next:ints",
    "The nodes of a linked list are numbered from 0 and node 0 is the head. next[i] is the node after node i, or -1 if node i is the last one. Some nodes may not be reachable. Return true if following the list from the head never ends. Try to use O(1) extra space.",
    "true or false",
    ["1 <= next.length <= 1000", "-1 <= next[i] < next.length"],
    [([2, -1, 3, 2],), ([1, -1],)],
    cycle_case,
)
def has_cycle(next):
    node, steps = 0, 0
    while node != -1 and steps <= len(next):
        node, steps = next[node], steps + 1
    return node != -1


def duplicate_case(k):
    n = size(k)
    nums = list(range(1, n + 1)) + [random.randint(1, n)]
    random.shuffle(nums)
    return (nums,)


@problem(
    "Find The Duplicate Number", "Medium", "nums:ints",
    "Given an array nums of n + 1 integers where each value is between 1 and n, exactly one value is repeated. Return it. Try to solve it without changing nums and with O(1) extra space.",
    "the repeated value",
    ["1 <= n <= 1000", "nums.length == n + 1"],
    [([3, 1, 4, 3, 2],), ([1, 1],)],
    duplicate_case,
)
def find_duplicate(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return x
        seen.add(x)


def lru_case(k):
    ops = []
    for _ in range(size(k, 100) + 2):
        key = random.randint(1, 4 + k)
        ops.append(f"get {key}" if random.random() < 0.5 else f"put {key} {random.randint(1, 99)}")
    return random.randint(1, 2 + k // 2), ops + ["get 1"]


@problem(
    "LRU Cache", "Medium", "capacity:int ops:ops",
    "Design a least recently used cache with the given capacity. 'get key' returns the value of key, or -1 if it is missing. 'put key value' sets the value. When the cache is over capacity, remove the key that was used least recently. Both get and put count as use. Aim for O(1) per operation.",
    "the result of every get, one per line",
    ["1 <= capacity <= 1000", "1 <= ops.length <= 1000", "0 <= key, value <= 10^4"],
    [(2, ["put 1 10", "put 2 20", "get 1", "put 3 30", "get 2", "get 3"]), (1, ["get 5"])],
    lru_case,
)
def lru_cache(capacity, ops):
    cache, out = OrderedDict(), []
    for op in ops:
        name, key, *value = op.split()
        if name == "get":
            out.append([cache.get(key, "-1")])
        else:
            cache[key] = value[0]
        if key in cache:
            cache.move_to_end(key)
        if len(cache) > capacity:
            cache.popitem(last=False)
    return out


@problem(
    "Merge K Sorted Lists", "Hard", "lists:rows",
    "Given k sorted linked lists, merge them into one sorted list. Each entry of lists is one list, with its length first.",
    "the values of the merged list",
    ["1 <= k <= 100", "1 <= length of each list <= 100", "-10^4 <= node value <= 10^4"],
    [([[3, 1, 5, 9], [2, 2, 6]],), ([[1, 4]],)],
    lambda k: ([[len(v), *sorted(v)] for v in (ints(random.randint(0, 5), -99, 99) for _ in range(k + 1))],),
)
def merge_k_lists(lists):
    return sorted(x for row in lists for x in row[1:])


def group_case(k):
    head = ints(k, 0, 99)
    return head, random.randint(1, min(len(head), 6))


@problem(
    "Reverse Nodes In K Group", "Hard", "head:ints k:int",
    "Given the values of a linked list, reverse the nodes k at a time. If fewer than k nodes are left at the end, keep them as they are.",
    "the values of the changed list",
    ["1 <= k <= length of the list <= 1000", "0 <= node value <= 1000"],
    [([5, 8, 1, 3, 9], 2), ([4, 6], 1)],
    group_case,
)
def reverse_k_group(head, k):
    out = []
    for i in range(0, len(head), k):
        part = head[i:i + k]
        out += part[::-1] if len(part) == k else part
    return out
