import random
from collections import Counter

from .common import grid, ints, problem, size


def square(k):
    n = min(k + 1, 10)
    return [[random.randint(-99, 99) for _ in range(n)] for _ in range(n)]


@problem(
    "Rotate Image", "Medium", "matrix:grid",
    "Given an n x n matrix, rotate it by 90 degrees clockwise. Try to do it in place.",
    "the rotated matrix, one row per line",
    ["1 <= n <= 20", "-1000 <= matrix[i][j] <= 1000"],
    [([[1, 2], [3, 4]],), ([[7]],)],
    lambda k: (square(k),),
)
def rotate_image(matrix):
    return [list(row) for row in zip(*matrix[::-1])]


@problem(
    "Spiral Matrix", "Medium", "matrix:grid",
    "Given a matrix, return its values in spiral order, starting at the top left and going clockwise.",
    "the values",
    ["1 <= rows, columns <= 20", "-100 <= matrix[i][j] <= 100"],
    [([[1, 2, 3], [4, 5, 6]],), ([[8], [9]],)],
    lambda k: (grid(k, -99, 99),),
)
def spiral(matrix):
    out = []
    while matrix:
        out += matrix[0]
        matrix = [list(row) for row in zip(*matrix[1:])][::-1]
    return out


@problem(
    "Set Matrix Zeroes", "Medium", "matrix:grid",
    "Given a matrix, if a cell is 0, set its whole row and column to 0. Only zeros from the original matrix count.",
    "the changed matrix, one row per line",
    ["1 <= rows, columns <= 100", "-1000 <= matrix[i][j] <= 1000"],
    [([[1, 2, 0], [4, 5, 6]],), ([[3]],)],
    lambda k: ([[random.choice([0] + [random.randint(1, 99)] * 9) for _ in row] for row in grid(k, 0, 1)],),
)
def set_zeroes(matrix):
    cols = [0 in col for col in zip(*matrix)]
    return [[0 if 0 in row or cols[c] else v for c, v in enumerate(row)] for row in matrix]


@problem(
    "Happy Number", "Easy", "n:int",
    "Replace a number by the sum of the squares of its digits and repeat. Return true if this reaches 1, and false if it loops forever.",
    "true or false",
    ["1 <= n <= 2^31 - 1"],
    [(23,), (4,)],
    lambda k: (random.randint(1, 10 ** min(9, k + 1)),),
)
def happy(n):
    seen = set()
    while n not in seen:
        seen.add(n)
        n = sum(int(d) ** 2 for d in str(n))
    return n == 1


def plus_case(k):
    digits = ints(k, 0, 9)
    digits[0] = random.randint(1, 9)
    for i in range(1, random.randint(0, len(digits)) + 1):
        if k % 2:
            digits[-i] = 9
    return (digits,)


@problem(
    "Plus One", "Easy", "digits:ints",
    "A large integer is given as an array of its digits from left to right, without leading zeros. Add one to it.",
    "the digits of the result",
    ["1 <= digits.length <= 100", "0 <= digits[i] <= 9"],
    [([4, 2, 9],), ([9, 9],)],
    plus_case,
)
def plus_one(digits):
    return [int(d) for d in str(int("".join(map(str, digits))) + 1)]


def pow_case(k):
    while True:
        x, n = random.randint(-300, 300) / 100, random.randint(-12, 12)
        if x and 0.001 < abs(x ** n) < 10**4:
            return x, n


@problem(
    "Pow(x, n)", "Medium", "x:float n:int",
    "Given a number x and an integer n, return x raised to the power n.",
    "the result with exactly 5 decimal places",
    ["-100 < x < 100", "-2^31 <= n <= 2^31 - 1", "x is not 0", "-10^4 <= result <= 10^4"],
    [(1.5, 3), (2.0, -2)],
    pow_case,
)
def power(x, n):
    return f"{x ** n:.5f}"


def digits_case(k):
    def number():
        n = random.randint(1, size(k, 80))
        return str(random.randint(10 ** (n - 1), 10 ** n - 1)) if k else str(random.randint(0, 9))

    return number(), number()


@problem(
    "Multiply Strings", "Medium", "num1:str num2:str",
    "Given two non-negative integers as strings, return their product as a string. Do not convert the whole strings to integers.",
    "the product",
    ["1 <= num1.length, num2.length <= 200", "There are no leading zeros except the number 0."],
    [("14", "203"), ("0", "77")],
    digits_case,
)
def multiply(num1, num2):
    return str(int(num1) * int(num2))


def squares_case(k):
    ops = []
    for _ in range(size(k, 80) + 2):
        x, y = random.randint(0, 3), random.randint(0, 3)
        ops.append(f"{random.choice(['add', 'add', 'count'])} {x} {y}")
    return (ops + ["count 0 0"],)


@problem(
    "Detect Squares", "Medium", "ops:ops",
    "'add x y' adds a point, and the same point can be added several times. 'count x y' returns how many ways there are to pick three added points that form a square with sides parallel to the axes and positive area together with (x, y).",
    "the result of every count, one per line",
    ["1 <= ops.length <= 1000", "0 <= x, y <= 1000"],
    [(["add 1 1", "add 1 3", "add 3 1", "count 3 3"],), (["count 2 2"],)],
    squares_case,
)
def detect_squares(ops):
    points, out = Counter(), []
    for op in ops:
        name, x, y = op.split()
        x, y = int(x), int(y)
        if name == "add":
            points[x, y] += 1
            continue
        total = 0
        for (a, b), n in points.items():
            if abs(a - x) == abs(b - y) > 0:
                total += n * points.get((x, b), 0) * points.get((a, y), 0)
        out.append([total])
    return out
