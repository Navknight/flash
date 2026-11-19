import heapq
import random
from collections import deque

from .common import grid, problem, size, word

SIDES = ((0, 1), (1, 0), (0, -1), (-1, 0))


def around(board, r, c):
    for a, b in SIDES:
        if 0 <= r + a < len(board) and 0 <= c + b < len(board[0]):
            yield r + a, c + b


def land(k, share):
    rows, cols = random.randint(1, 2 + k), random.randint(1, 2 + k)
    return [[int(random.random() < share) for _ in range(cols)] for _ in range(rows)]


def islands(board):
    seen, sizes = set(), []
    for r in range(len(board)):
        for c in range(len(board[0])):
            if not board[r][c] or (r, c) in seen:
                continue
            stack, count = [(r, c)], 0
            seen.add((r, c))
            while stack:
                cell = stack.pop()
                count += 1
                for n in around(board, *cell):
                    if board[n[0]][n[1]] and n not in seen:
                        seen.add(n)
                        stack.append(n)
            sizes.append(count)
    return sizes


@problem(
    "Number of Islands", "Medium", "grid:grid",
    "Given a grid where 1 is land and 0 is water, return the number of islands. An island is a group of land cells connected horizontally or vertically.",
    "the number of islands",
    ["1 <= rows, columns <= 100"],
    [([[1, 1, 0], [0, 0, 1], [1, 0, 1]],), ([[0]],)],
    lambda k: (land(k, 0.5),),
)
def num_islands(grid):
    return len(islands(grid))


@problem(
    "Max Area of Island", "Medium", "grid:grid",
    "Given a grid where 1 is land and 0 is water, return the number of cells in the largest island, or 0 if there is no land. Cells connect horizontally and vertically.",
    "the largest area",
    ["1 <= rows, columns <= 100"],
    [([[1, 0, 1], [1, 0, 1], [0, 0, 1]],), ([[0, 0]],)],
    lambda k: (land(k, 0.55),),
)
def max_area(grid):
    return max(islands(grid), default=0)


@problem(
    "Pacific Atlantic Water Flow", "Medium", "heights:grid",
    "heights[r][c] is the height of a cell on an island. The Pacific touches the top and left edges and the Atlantic touches the bottom and right edges. Water flows from a cell to a neighbour (up, down, left, right) of equal or lower height, and from an edge cell into its ocean. Return all cells from which water can reach both oceans.",
    "one cell per line as row column (from 0), sorted",
    ["1 <= rows, columns <= 100", "0 <= heights[r][c] <= 10^5"],
    [([[1, 2, 3], [8, 9, 4], [7, 6, 5]],), ([[4]],)],
    lambda k: (grid(k, 0, 8),),
)
def pacific_atlantic(heights):
    rows, cols = len(heights), len(heights[0])

    def reach(start):
        seen, stack = set(start), list(start)
        while stack:
            r, c = stack.pop()
            for n in around(heights, r, c):
                if n not in seen and heights[n[0]][n[1]] >= heights[r][c]:
                    seen.add(n)
                    stack.append(n)
        return seen

    cells = [(r, c) for r in range(rows) for c in range(cols)]
    pacific = reach([x for x in cells if x[0] == 0 or x[1] == 0])
    atlantic = reach([x for x in cells if x[0] == rows - 1 or x[1] == cols - 1])
    return [list(x) for x in sorted(pacific & atlantic)]


@problem(
    "Surrounded Regions", "Medium", "board:chars",
    "Given a board of 'X' and 'O', capture every region of connected 'O' cells that does not touch the border by turning it into 'X'. Cells connect horizontally and vertically.",
    "the board after capturing, one row per line",
    ["1 <= rows, columns <= 100"],
    [(["XXXX", "XOOX", "XXXO"],), (["O"],)],
    lambda k: ([word(3 + k, "XOO" if k % 2 else "XXO") for _ in range(random.randint(1, 3 + k))],),
)
def surrounded(board):
    rows, cols = len(board), len(board[0])
    edge = [(r, c) for r in range(rows) for c in range(cols) if r in (0, rows - 1) or c in (0, cols - 1)]
    stack = [x for x in edge if board[x[0]][x[1]] == "O"]
    safe = set(stack)
    while stack:
        for n in around(board, *stack.pop()):
            if board[n[0]][n[1]] == "O" and n not in safe:
                safe.add(n)
                stack.append(n)
    return [["".join("O" if (r, c) in safe else "X" for c in range(cols))] for r in range(rows)]


@problem(
    "Rotting Oranges", "Medium", "grid:grid",
    "In a grid, 0 is an empty cell, 1 is a fresh orange and 2 is a rotten orange. Every minute, fresh oranges next to a rotten one (up, down, left, right) rot too. Return the minutes until no fresh orange is left, or -1 if that never happens.",
    "the minutes or -1",
    ["1 <= rows, columns <= 100"],
    [([[2, 1, 0], [1, 1, 1]],), ([[2, 0, 1]],)],
    lambda k: ([[random.choice([1, 1, 1, 1, 1, 0, 2]) for _ in range(2 + k)] for _ in range(random.randint(1, 2 + k))],),
)
def rotting(grid):
    cells = [(r, c) for r in range(len(grid)) for c in range(len(grid[0]))]
    row, minutes = [x for x in cells if grid[x[0]][x[1]] == 2], 0
    while True:
        new = {n for x in row for n in around(grid, *x) if grid[n[0]][n[1]] == 1}
        if not new:
            break
        for r, c in new:
            grid[r][c] = 2
        row, minutes = list(new), minutes + 1
    return -1 if any(1 in r for r in grid) else minutes


WALL, EMPTY = -1, 2147483647


@problem(
    "Walls And Gates", "Medium", "rooms:grid",
    "In a grid, -1 is a wall, 0 is a gate and 2147483647 is an empty room. Fill each empty room with the distance to its nearest gate, moving up, down, left and right. Rooms that cannot reach a gate keep their value.",
    "the filled grid, one row per line",
    ["1 <= rows, columns <= 100"],
    [([[2147483647, -1, 0], [2147483647, 2147483647, 2147483647]],), ([[-1]],)],
    lambda k: ([[random.choice([EMPTY, EMPTY, EMPTY, WALL, 0 if random.random() < 0.4 else EMPTY]) for _ in range(min(10, 2 + k))] for _ in range(random.randint(1, 2 + k))],),
)
def walls_and_gates(rooms):
    queue = deque((r, c) for r in range(len(rooms)) for c in range(len(rooms[0])) if rooms[r][c] == 0)
    while queue:
        r, c = queue.popleft()
        for a, b in around(rooms, r, c):
            if rooms[a][b] == EMPTY:
                rooms[a][b] = rooms[r][c] + 1
                queue.append((a, b))
    return rooms


def courses_case(k):
    n = max(2, size(k, 40))
    order = random.sample(range(n), n)
    pairs = set()
    for _ in range(random.randint(1, 2 * n)):
        i, j = sorted(random.sample(range(n), 2))
        pairs.add((order[j], order[i]))
    if random.random() < 0.3:
        a, b = random.choice(sorted(pairs))
        pairs.add((b, a))
    return n, [list(p) for p in random.sample(sorted(pairs), len(pairs))]


def course_order(n, pairs):
    after = [[] for _ in range(n)]
    needs = [0] * n
    for a, b in pairs:
        after[b].append(a)
        needs[a] += 1
    heap, order = [i for i in range(n) if needs[i] == 0], []
    while heap:
        x = heapq.heappop(heap)
        order.append(x)
        for y in after[x]:
            needs[y] -= 1
            if needs[y] == 0:
                heapq.heappush(heap, y)
    return order if len(order) == n else []


@problem(
    "Course Schedule", "Medium", "numCourses:int prerequisites:rows",
    "There are numCourses courses numbered from 0. Each entry a b of prerequisites means you must finish course b before course a. Return true if you can finish all courses.",
    "true or false",
    ["1 <= numCourses <= 1000", "1 <= prerequisites.length <= 2000", "All entries are distinct."],
    [(3, [[1, 0], [2, 1]]), (2, [[0, 1], [1, 0]])],
    courses_case,
)
def course_schedule(numCourses, prerequisites):
    return bool(course_order(numCourses, prerequisites))


@problem(
    "Course Schedule II", "Medium", "numCourses:int prerequisites:rows",
    "There are numCourses courses numbered from 0. Each entry a b of prerequisites means you must finish course b before course a. Return an order in which you can finish all courses. Whenever several courses are available, take the one with the smallest number.",
    "the order of the courses, or none if it is impossible",
    ["1 <= numCourses <= 1000", "1 <= prerequisites.length <= 2000", "All entries are distinct."],
    [(4, [[0, 3], [2, 0]]), (2, [[0, 1], [1, 0]])],
    courses_case,
)
def course_schedule_ii(numCourses, prerequisites):
    return course_order(numCourses, prerequisites)


def find(parent, x):
    while parent[x] != x:
        x = parent[x]
    return x


def random_tree_edges(n):
    return [[random.randint(1, i - 1), i] for i in range(2, n + 1)]


def redundant_case(k):
    n = max(3, size(k, 60))
    names = [0] + random.sample(range(1, n + 1), n)
    edges = random_tree_edges(n)
    while True:
        a, b = sorted(random.sample(range(1, n + 1), 2))
        if [a, b] not in edges:
            break
    edges = [sorted((names[x], names[y])) for x, y in edges + [[a, b]]]
    random.shuffle(edges)
    return (edges,)


@problem(
    "Redundant Connection", "Medium", "edges:rows",
    "A tree with n nodes numbered from 1 to n had one extra edge added to it. Given all the edges, return the edge that can be removed to get a tree again. If there are several, return the one that comes last in the input.",
    "the two ends of the edge as given",
    ["3 <= n <= 1000", "edges.length == n"],
    [([[1, 2], [2, 3], [1, 3]],), ([[1, 4], [2, 4], [3, 4], [2, 3]],)],
    redundant_case,
)
def redundant(edges):
    parent = list(range(len(edges) + 1))
    for a, b in edges:
        x, y = find(parent, a), find(parent, b)
        if x == y:
            return [a, b]
        parent[x] = y


def graph_case(k):
    n = max(2, size(k, 60))
    pairs = {tuple(sorted(random.sample(range(n), 2))) for _ in range(random.randint(1, n))}
    return n, [list(p) for p in random.sample(sorted(pairs), len(pairs))]


def components(n, edges):
    parent = list(range(n))
    for a, b in edges:
        parent[find(parent, a)] = find(parent, b)
    return sum(parent[i] == i for i in range(n))


@problem(
    "Number of Connected Components In An Undirected Graph", "Medium", "n:int edges:rows",
    "Given an undirected graph with n nodes numbered from 0 and a list of edges, return the number of connected components.",
    "the number of components",
    ["1 <= n <= 1000", "1 <= edges.length <= 2000", "There are no repeated edges or self loops."],
    [(5, [[0, 1], [3, 4]]), (2, [[0, 1]])],
    graph_case,
)
def count_components(n, edges):
    return components(n, edges)


def valid_tree_case(k):
    n, edges = graph_case(k)
    if k % 2:
        edges = [[a - 1, b - 1] for a, b in random_tree_edges(n)]
        random.shuffle(edges)
    return n, edges


@problem(
    "Graph Valid Tree", "Medium", "n:int edges:rows",
    "Given an undirected graph with n nodes numbered from 0 and a list of edges, return true if the graph is a tree.",
    "true or false",
    ["1 <= n <= 1000", "1 <= edges.length <= 2000", "There are no repeated edges or self loops."],
    [(4, [[0, 1], [1, 2], [1, 3]]), (3, [[0, 1], [1, 2], [0, 2]])],
    valid_tree_case,
)
def valid_tree(n, edges):
    return len(edges) == n - 1 and components(n, edges) == 1


def ladder_case(k):
    length = random.randint(2, 3)
    words = sorted({word(length, "abcd") for _ in range(max(2, size(k, 50)))})
    begin = word(length, "abcd")
    return begin, random.choice([w for w in words if w != begin] or ["d" * length]), words


@problem(
    "Word Ladder", "Hard", "beginWord:str endWord:str wordList:strs",
    "A transformation changes exactly one letter, and every word after beginWord must be in wordList. Return the number of words in the shortest sequence from beginWord to endWord, counting both, or 0 if there is none.",
    "the number of words, or 0",
    ["1 <= word length <= 10", "1 <= wordList.length <= 500", "beginWord != endWord", "All words have the same length."],
    [("cold", "warm", ["cord", "card", "ward", "warm", "bold"]), ("ab", "cd", ["ad"])],
    ladder_case,
)
def word_ladder(beginWord, endWord, wordList):
    left, row, steps = set(wordList) - {beginWord}, [beginWord], 1
    while row:
        if endWord in row:
            return steps
        row = [w for w in left if any(sum(a != b for a, b in zip(w, x)) == 1 for x in row)]
        left -= set(row)
        steps += 1
    return 0
