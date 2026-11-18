import random

from .common import build, distinct, flatten, ints, problem, random_bst, random_tree

LIMIT = "1 <= number of nodes <= 500"
VALUES = "-1000 <= node value <= 1000"


def tree(k, low=-50, high=50):
    return random_tree(ints(k, low, high, 100))


def bst(k):
    return random_bst(distinct(k, 0, 400, 100))


def inorder(node):
    return inorder(node.left) + [node.val] + inorder(node.right) if node else []


def depth(node):
    return 1 + max(depth(node.left), depth(node.right)) if node else 0


@problem(
    "Invert Binary Tree", "Easy", "root:tree",
    "Given the root of a binary tree, mirror it by swapping the left and right child of every node.",
    "the inverted tree in level order, with null for a missing child and no trailing nulls",
    [LIMIT, VALUES],
    [([5, 2, 8, 1],), ([1, None, 3],)],
    lambda k: (tree(k),),
)
def invert_tree(root):
    def go(node):
        if node:
            node.left, node.right = go(node.right), go(node.left)
        return node

    return flatten(go(build(root)))


@problem(
    "Maximum Depth of Binary Tree", "Easy", "root:tree",
    "Given the root of a binary tree, return the number of nodes on the longest path from the root down to a leaf.",
    "the depth",
    [LIMIT, VALUES],
    [([4, 2, 7, None, 3],), ([6],)],
    lambda k: (tree(k),),
)
def max_depth(root):
    return depth(build(root))


@problem(
    "Diameter of Binary Tree", "Easy", "root:tree",
    "Given the root of a binary tree, return the number of edges on the longest path between any two nodes. The path does not have to pass through the root.",
    "the diameter",
    [LIMIT, VALUES],
    [([1, 2, 3, 4, 5],), ([8],)],
    lambda k: (tree(k),),
)
def diameter(root):
    def go(node):
        if not node:
            return 0
        return max(depth(node.left) + depth(node.right), go(node.left), go(node.right))

    return go(build(root))


def balanced_case(k):
    if k % 2:
        return (tree(k),)
    return (random_tree(ints(k // 3, 0, 9)),)


@problem(
    "Balanced Binary Tree", "Easy", "root:tree",
    "Given the root of a binary tree, return true if for every node the depths of its two subtrees differ by at most 1.",
    "true or false",
    [LIMIT, VALUES],
    [([3, 1, 6, 0],), ([1, 2, None, 3],)],
    balanced_case,
)
def is_balanced(root):
    def go(node):
        if not node:
            return True
        return abs(depth(node.left) - depth(node.right)) <= 1 and go(node.left) and go(node.right)

    return go(build(root))


def same_case(k):
    p = tree(k, 0, 9)
    q = p[:]
    if random.random() < 0.5:
        i = random.choice([i for i, v in enumerate(q) if v is not None])
        q[i] += 1
    return p, q


@problem(
    "Same Tree", "Easy", "p:tree q:tree",
    "Given the roots of two binary trees p and q, return true if they have the same shape and the same values.",
    "true or false",
    [LIMIT, VALUES],
    [([1, 2, 3], [1, 2, 3]), ([1, 2], [1, None, 2])],
    same_case,
)
def same_tree(p, q):
    return p == q


def subtree_case(k):
    root = build(tree(k, 0, 3))
    nodes, stack = [], [root]
    while stack:
        node = stack.pop()
        if node:
            nodes.append(node)
            stack += [node.left, node.right]
    sub = flatten(random.choice(nodes))
    if random.random() < 0.5:
        sub[-1] += 1
    return flatten(root), sub


@problem(
    "Subtree of Another Tree", "Easy", "root:tree subRoot:tree",
    "Given the roots of two binary trees root and subRoot, return true if some node of root together with all of its descendants is the same tree as subRoot.",
    "true or false",
    [LIMIT, VALUES],
    [([3, 4, 5, 1, 2], [4, 1, 2]), ([1, 2], [1])],
    subtree_case,
)
def is_subtree(root, subRoot):
    def go(node):
        return node and (flatten(node) == subRoot or go(node.left) or go(node.right))

    return bool(go(build(root)))


def lca_case(k):
    values = distinct(k + 1 if k < 9 else 9, 0, 400, 100)
    p, q = random.sample(values, 2)
    return random_bst(values), p, q


@problem(
    "Lowest Common Ancestor of a Binary Search Tree", "Medium", "root:tree p:int q:int",
    "Given the root of a binary search tree and two values p and q in it, return the value of the lowest node that has both p and q as descendants. A node counts as its own descendant.",
    "the value of the common ancestor",
    ["2 <= number of nodes <= 500", "All values are distinct.", "p != q"],
    [([6, 2, 8, 0, 4], 0, 4), ([2, 1], 2, 1)],
    lca_case,
)
def lowest_common_ancestor(root, p, q):
    node = build(root)
    while (p < node.val) == (q < node.val) and node.val not in (p, q):
        node = node.left if p < node.val else node.right
    return node.val


def levels(root):
    out, row = [], [build(root)]
    while row:
        out.append([n.val for n in row])
        row = [c for n in row for c in (n.left, n.right) if c]
    return out


@problem(
    "Binary Tree Level Order Traversal", "Medium", "root:tree",
    "Given the root of a binary tree, return its values level by level, from left to right.",
    "one level per line",
    [LIMIT, VALUES],
    [([3, 9, 20, None, None, 15, 7],), ([1],)],
    lambda k: (tree(k),),
)
def level_order(root):
    return levels(root)


@problem(
    "Binary Tree Right Side View", "Medium", "root:tree",
    "Given the root of a binary tree, return the values you see when looking at it from the right side, from top to bottom.",
    "the visible values",
    [LIMIT, VALUES],
    [([1, 2, 3, None, 5],), ([4, 2],)],
    lambda k: (tree(k),),
)
def right_side_view(root):
    return [row[-1] for row in levels(root)]


@problem(
    "Count Good Nodes In Binary Tree", "Medium", "root:tree",
    "Given the root of a binary tree, a node is good if no node on the path from the root to it has a greater value. Return the number of good nodes.",
    "the number of good nodes",
    [LIMIT, VALUES],
    [([4, 2, 6, 4, 1],), ([3, 3],)],
    lambda k: (tree(k),),
)
def good_nodes(root):
    def go(node, top):
        if not node:
            return 0
        top = max(top, node.val)
        return (node.val == top) + go(node.left, top) + go(node.right, top)

    return go(build(root), -10**9)


def validate_case(k):
    values = bst(k)
    if random.random() < 0.5:
        i = random.choice([i for i, v in enumerate(values) if v is not None])
        values[i] += random.randint(-40, 40)
    return (values,)


@problem(
    "Validate Binary Search Tree", "Medium", "root:tree",
    "Given the root of a binary tree, return true if it is a valid binary search tree: for every node, all values in its left subtree are smaller and all values in its right subtree are greater.",
    "true or false",
    [LIMIT, VALUES],
    [([5, 2, 9, 1, 3],), ([5, 2, 9, None, 6],)],
    validate_case,
)
def validate_bst(root):
    values = inorder(build(root))
    return all(a < b for a, b in zip(values, values[1:]))


def kth_case(k):
    root = bst(k)
    return root, random.randint(1, sum(v is not None for v in root))


@problem(
    "Kth Smallest Element In a Bst", "Medium", "root:tree k:int",
    "Given the root of a binary search tree and an integer k, return the kth smallest value in the tree, counting from 1.",
    "the kth smallest value",
    [LIMIT, "1 <= k <= number of nodes"],
    [([5, 3, 8, 1, 4], 3), ([2], 1)],
    kth_case,
)
def kth_smallest(root, k):
    return inorder(build(root))[k - 1]


def orders_case(k):
    root = build(random_tree(distinct(k, -300, 300, 100)))

    def preorder(node):
        return [node.val] + preorder(node.left) + preorder(node.right) if node else []

    return preorder(root), inorder(root)


@problem(
    "Construct Binary Tree From Preorder And Inorder Traversal", "Medium", "preorder:ints inorder:ints",
    "Given the preorder and inorder traversals of a binary tree with distinct values, build the tree.",
    "the tree in level order, with null for a missing child and no trailing nulls",
    [LIMIT, VALUES],
    [([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]), ([1, 2], [2, 1])],
    orders_case,
)
def build_tree(preorder, inorder):
    def go(pre, ino):
        if not pre:
            return None
        node = build([pre[0]])
        i = ino.index(pre[0])
        node.left = go(pre[1:i + 1], ino[:i])
        node.right = go(pre[i + 1:], ino[i + 1:])
        return node

    return flatten(go(preorder, inorder))


@problem(
    "Binary Tree Maximum Path Sum", "Hard", "root:tree",
    "A path in a binary tree is a sequence of connected nodes where each node appears at most once. It does not have to pass through the root. Given the root, return the largest sum of any non-empty path.",
    "the largest path sum",
    [LIMIT, VALUES],
    [([-10, 9, 20, None, None, 15, 7],), ([-3],)],
    lambda k: (tree(k),),
)
def max_path_sum(root):
    best = -10**9

    def go(node):
        nonlocal best
        if not node:
            return 0
        left, right = max(0, go(node.left)), max(0, go(node.right))
        best = max(best, node.val + left + right)
        return node.val + max(left, right)

    go(build(root))
    return best
