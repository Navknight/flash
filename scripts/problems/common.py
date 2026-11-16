import random
from collections import deque

problems = []
LENGTHS = [1, 2, 3, 5, 8, 15, 30, 50, 80, 120]

INPUT_TEXT = {
    "int": "{} on one line",
    "float": "{} on one line",
    "str": "{} on one line",
    "ints": "the length of {} on one line, then its values on the next line",
    "tree": "the number of values in {} on one line, then the values in level order (null for a missing child)",
    "strs": "the length of {} on one line, then one string per line",
    "ops": "the number of operations on one line, then one operation per line",
    "rows": "the length of {} on one line, then one entry per line",
    "grid": "the rows and columns of {} on one line, then one row per line",
    "chars": "the rows and columns of {} on one line, then one row per line without spaces",
}


def problem(title, difficulty, args, text, output, limits, samples, gen):
    def save(solve):
        problems.append({
            "title": title,
            "difficulty": difficulty,
            "args": [a.split(":") for a in args.split()],
            "text": text.strip(),
            "output": output,
            "limits": limits,
            "samples": samples,
            "gen": gen,
            "solve": solve,
        })
        return solve

    return save


def join(values):
    return " ".join("null" if v is None else str(v) for v in values)


def write(kind, value):
    if kind in ("ints", "tree"):
        return f"{len(value)}\n{join(value)}"
    if kind in ("strs", "ops"):
        return "\n".join([str(len(value)), *value])
    if kind == "rows":
        return "\n".join([str(len(value)), *map(join, value)])
    if kind == "grid":
        return "\n".join([f"{len(value)} {len(value[0])}", *map(join, value)])
    if kind == "chars":
        return "\n".join([f"{len(value)} {len(value[0])}", *value])
    return str(value)


def show(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if not isinstance(value, list):
        return str(value)
    if not value:
        return "none"
    if isinstance(value[0], list):
        return "\n".join(map(join, value))
    return join(value)


# random input helpers, k goes from 0 (tiny) to 9 (large)
def size(k, most=120):
    return min(LENGTHS[k], most)


def ints(k, low, high, most=120):
    return [random.randint(low, high) for _ in range(size(k, most))]


def distinct(k, low, high, most=120):
    return random.sample(range(low, high + 1), min(size(k, most), high - low + 1))


def word(length, letters="abc"):
    return "".join(random.choice(letters) for _ in range(length))


def grid(k, low, high, most=10):
    rows, cols = random.randint(1, min(k + 1, most)), random.randint(1, min(k + 2, most))
    return [[random.randint(low, high) for _ in range(cols)] for _ in range(rows)]


class Node:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right


def build(values):
    if not values:
        return None
    rest = iter(values[1:])
    root = Node(values[0])
    queue = deque([root])
    while queue:
        node = queue.popleft()
        for side in ("left", "right"):
            val = next(rest, None)
            if val is not None:
                setattr(node, side, Node(val))
                queue.append(getattr(node, side))
    return root


def flatten(root):
    out, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        out.append(node.val if node else None)
        if node:
            queue += [node.left, node.right]
    while out and out[-1] is None:
        out.pop()
    return out


def random_tree(values):
    root = Node(values[0])
    for val in values[1:]:
        node = root
        while True:
            side = random.choice(("left", "right"))
            if getattr(node, side) is None:
                setattr(node, side, Node(val))
                break
            node = getattr(node, side)
    return flatten(root)


def random_bst(values):
    root = Node(values[0])
    for val in values[1:]:
        node = root
        while True:
            side = "left" if val < node.val else "right"
            if getattr(node, side) is None:
                setattr(node, side, Node(val))
                break
            node = getattr(node, side)
    return flatten(root)
