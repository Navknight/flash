import heapq
import random

from .common import grid, problem, size


def itinerary_case(k):
    ports = ["JFK", "DEL", "BOM", "SIN", "LHR", "DXB"][:2 + k // 2]
    path = ["JFK"]
    for _ in range(size(k, 50)):
        path.append(random.choice([p for p in ports if p != path[-1]]))
    tickets = [list(t) for t in zip(path, path[1:])]
    random.shuffle(tickets)
    return (tickets,)


@problem(
    "Reconstruct Itinerary", "Hard", "tickets:rows",
    "Each entry of tickets is a flight from one airport to another. Starting from JFK, use every ticket exactly once. At least one such itinerary exists. If there are several, return the one that comes first in alphabetical order when compared airport by airport.",
    "the airports in order",
    ["1 <= tickets.length <= 300", "Airport names are three uppercase letters."],
    [([["JFK", "DEL"], ["DEL", "BOM"], ["BOM", "JFK"]],), ([["JFK", "SIN"]],)],
    itinerary_case,
)
def itinerary(tickets):
    flights = {}
    for a, b in sorted(tickets, reverse=True):
        flights.setdefault(a, []).append(b)
    out = []

    def visit(port):
        while flights.get(port):
            visit(flights[port].pop())
        out.append(port)

    visit("JFK")
    return out[::-1]


def points_case(k):
    n = size(k, 50)
    return ([list(p) for p in random.sample([(x, y) for x in range(-20, 21) for y in range(-20, 21)], n)],)


@problem(
    "Min Cost to Connect All Points", "Medium", "points:rows",
    "Given an array of distinct points x y, the cost of connecting two points is |x1 - x2| + |y1 - y2|. Return the smallest total cost that connects all points.",
    "the smallest cost",
    ["1 <= points.length <= 300", "-10^6 <= x, y <= 10^6"],
    [([[0, 0], [3, 1], [1, 4]],), ([[5, 5]],)],
    points_case,
)
def min_cost_points(points):
    far = {i: 10**12 for i in range(len(points))}
    far[0], total = 0, 0
    while far:
        i = min(far, key=far.get)
        total += far.pop(i)
        for j in far:
            cost = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
            far[j] = min(far[j], cost)
    return total


def directed(n, count, high):
    edges = {}
    for _ in range(count):
        edges[tuple(random.sample(range(n), 2))] = random.randint(1, high)
    return [[a, b, w] for (a, b), w in edges.items()]


def delay_case(k):
    n = max(2, size(k, 30))
    edges = directed(n, random.randint(n, 4 * n), 50)
    return [[a + 1, b + 1, w] for a, b, w in edges], n, random.randint(1, n)


@problem(
    "Network Delay Time", "Medium", "times:rows n:int k:int",
    "A network has n nodes numbered from 1. Each entry u v w of times is a one-way link from u to v that takes w time. A signal starts at node k. Return the time until every node has it, or -1 if some node never gets it.",
    "the time or -1",
    ["1 <= k <= n <= 100", "1 <= times.length <= 6000", "1 <= w <= 100", "All pairs u v are distinct."],
    [([[1, 2, 4], [1, 3, 1], [3, 2, 2]], 3, 1), ([[1, 2, 5]], 2, 2)],
    delay_case,
)
def network_delay(times, n, k):
    dist = {}
    heap = [(0, k)]
    while heap:
        d, u = heapq.heappop(heap)
        if u in dist:
            continue
        dist[u] = d
        for a, b, w in times:
            if a == u and b not in dist:
                heapq.heappush(heap, (d + w, b))
    return max(dist.values()) if len(dist) == n else -1


def swim_case(k):
    n = k + 1
    values = random.sample(range(n * n), n * n)
    return ([values[i * n:(i + 1) * n] for i in range(n)],)


@problem(
    "Swim In Rising Water", "Hard", "grid:grid",
    "grid is an n x n board of distinct heights from 0 to n*n - 1. At time t the water level is t, and you can swim between two neighbouring cells (up, down, left, right) when both heights are at most t. Swimming takes no time. Return the least time to get from the top left cell to the bottom right cell.",
    "the least time",
    ["1 <= n <= 50"],
    [([[0, 3], [1, 2]],), ([[0]],)],
    swim_case,
)
def swim(grid):
    n, seen = len(grid), {(0, 0)}
    heap = [(grid[0][0], 0, 0)]
    while True:
        t, r, c = heapq.heappop(heap)
        if r == c == n - 1:
            return t
        for a, b in ((r, c + 1), (r + 1, c), (r, c - 1), (r - 1, c)):
            if 0 <= a < n and 0 <= b < n and (a, b) not in seen:
                seen.add((a, b))
                heapq.heappush(heap, (max(t, grid[a][b]), a, b))


def alien_case(k):
    letters = random.sample("abcdefgh", random.randint(2, min(8, 2 + k)))
    rank = {c: i for i, c in enumerate(letters)}
    words = {"".join(random.choice(letters) for _ in range(random.randint(1, 4))) for _ in range(size(k, 30))}
    words = sorted(words, key=lambda w: [rank[c] for c in w])
    if random.random() < 0.25 and len(words) > 1:
        i, j = random.sample(range(len(words)), 2)
        words[i], words[j] = words[j], words[i]
    return (words,)


@problem(
    "Alien Dictionary", "Hard", "words:strs",
    "An alien language uses lowercase English letters in an unknown order. Given words sorted by the rules of that language, return the letters in an order that fits. If several orders fit, return the one that is smallest in normal alphabetical order. A word that comes after a longer word starting with it makes the list invalid.",
    "the letters as one string, or none if no order fits",
    ["1 <= words.length <= 100", "1 <= words[i].length <= 50"],
    [(["wa", "wb", "ab"],), (["b", "a", "b"],)],
    alien_case,
)
def alien(words):
    after = {c: set() for w in words for c in w}
    for a, b in zip(words, words[1:]):
        pair = next(((x, y) for x, y in zip(a, b) if x != y), None)
        if pair:
            after[pair[0]].add(pair[1])
        elif len(a) > len(b):
            return "none"
    order = ""
    while after:
        free = [c for c in after if not any(c in s for s in after.values())]
        if not free:
            return "none"
        order += min(free)
        del after[min(free)]
    return order


def flights_case(k):
    n = max(2, size(k, 20))
    src, dst = random.sample(range(n), 2)
    return n, directed(n, random.randint(n, 4 * n), 90), src, dst, random.randint(0, 3)


@problem(
    "Cheapest Flights Within K Stops", "Medium", "n:int flights:rows src:int dst:int k:int",
    "There are n cities numbered from 0. Each entry a b p of flights is a flight from a to b that costs p. Return the cheapest price from src to dst with at most k stops in between, or -1 if there is none.",
    "the price or -1",
    ["2 <= n <= 100", "1 <= flights.length <= 5000", "0 <= k < 100", "src != dst"],
    [(3, [[0, 1, 5], [1, 2, 5], [0, 2, 20]], 0, 2, 1), (2, [[1, 0, 3]], 0, 1, 0)],
    flights_case,
)
def cheapest(n, flights, src, dst, k):
    cost = [10**9] * n
    cost[src] = 0
    for _ in range(k + 1):
        new = cost[:]
        for a, b, p in flights:
            new[b] = min(new[b], cost[a] + p)
        cost = new
    return cost[dst] if cost[dst] < 10**9 else -1
