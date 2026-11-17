import random

from .common import ints, problem, size, word


def brackets_case(k):
    s = ""
    for _ in range(size(k, 50)):
        pair = random.choice(["()", "[]", "{}"])
        i = random.randint(0, len(s))
        s = s[:i] + pair + s[i:]
    if random.random() < 0.5:
        i = random.randrange(len(s))
        s = s[:i] + random.choice("()[]{}") + s[i + 1:]
    return (s,)


@problem(
    "Valid Parentheses", "Easy", "s:str",
    "Given a string s made of the characters ()[]{}, return true if every bracket is closed by the same type of bracket in the right order.",
    "true or false",
    ["1 <= s.length <= 1000"],
    [("{[()()]}",), ("[(])",)],
    brackets_case,
)
def valid_parentheses(s):
    stack = []
    for c in s:
        if c in "([{":
            stack.append(c)
        elif not stack or stack.pop() + c not in ("()", "[]", "{}"):
            return False
    return not stack


def min_stack_case(k):
    ops, height = [], 0
    for _ in range(size(k) + 3):
        op = random.choice(["push", "push", "pop", "top", "getMin"]) if height else "push"
        if op == "push":
            op = f"push {random.randint(-50, 50)}"
            height += 1
        elif op == "pop":
            height -= 1
        ops.append(op)
    if height == 0:
        ops.append("push 4")
    return (ops + ["getMin"],)


@problem(
    "Min Stack", "Medium", "ops:ops",
    "Design a stack that supports push x, pop, top and getMin, where getMin returns the smallest value in the stack. pop, top and getMin are never called on an empty stack. Aim for O(1) per operation.",
    "the result of every top and getMin, one per line",
    ["1 <= ops.length <= 1000", "-10^9 <= x <= 10^9"],
    [(["push 5", "push 2", "getMin", "pop", "getMin"],), (["push 1", "top"],)],
    min_stack_case,
)
def min_stack(ops):
    stack, out = [], []
    for op in ops:
        if op.startswith("push"):
            stack.append(int(op.split()[1]))
        elif op == "pop":
            stack.pop()
        else:
            out.append([stack[-1] if op == "top" else min(stack)])
    return out


def rpn_case(k):
    while True:
        tokens, depth = [], 0
        for _ in range(size(k, 30)):
            if depth >= 2 and random.random() < 0.6:
                tokens.append(random.choice("+-*/"))
                depth -= 1
            else:
                tokens.append(str(random.randint(-12, 12)))
                depth += 1
        while depth > 1:
            tokens.append(random.choice("+-*"))
            depth -= 1
        try:
            if abs(eval_rpn(tokens)) < 10**9:
                return (tokens,)
        except ZeroDivisionError:
            pass


@problem(
    "Evaluate Reverse Polish Notation", "Medium", "tokens:strs",
    "Given an array tokens that forms an arithmetic expression in Reverse Polish Notation, return its value. The operators are + - * and /. Division truncates toward zero and never divides by zero. All values fit in a 64-bit integer.",
    "the value of the expression",
    ["1 <= tokens.length <= 1000", "tokens[i] is an operator or an integer"],
    [(["7", "2", "-", "3", "*"],), (["9", "4", "/"],)],
    rpn_case,
)
def eval_rpn(tokens):
    stack = []
    for t in tokens:
        if t not in ("+", "-", "*", "/"):
            stack.append(int(t))
            continue
        b, a = stack.pop(), stack.pop()
        if t == "+":
            stack.append(a + b)
        elif t == "-":
            stack.append(a - b)
        elif t == "*":
            stack.append(a * b)
        else:
            q = abs(a) // abs(b)
            stack.append(q if (a < 0) == (b < 0) else -q)
        if abs(stack[-1]) > 2**62:
            raise ZeroDivisionError
    return stack[0]


@problem(
    "Generate Parentheses", "Medium", "n:int",
    "Given n pairs of parentheses, return every well-formed combination.",
    "one combination per line, in sorted order ('(' comes before ')')",
    ["1 <= n <= 6"],
    [(3,), (1,)],
    lambda k: (random.randint(1, 6),),
)
def generate_parentheses(n):
    out = []

    def go(s, opened, closed):
        if len(s) == 2 * n:
            out.append([s])
            return
        if opened < n:
            go(s + "(", opened + 1, closed)
        if closed < opened:
            go(s + ")", opened, closed + 1)

    go("", 0, 0)
    return out


@problem(
    "Daily Temperatures", "Medium", "temperatures:ints",
    "Given an array temperatures, return an array answer where answer[i] is the number of days to wait after day i for a warmer day, or 0 if there is none.",
    "the values of answer",
    ["1 <= temperatures.length <= 1000", "30 <= temperatures[i] <= 100"],
    [([60, 58, 59, 65, 61],), ([90, 80, 70],)],
    lambda k: (ints(k, 30, 100),),
)
def daily_temperatures(temperatures):
    answer, stack = [0] * len(temperatures), []
    for i, t in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < t:
            j = stack.pop()
            answer[j] = i - j
        stack.append(i)
    return answer


def fleet_case(k):
    n = size(k, 60)
    position = random.sample(range(200), n)
    return random.randint(200, 260), position, [random.randint(1, 15) for _ in range(n)]


@problem(
    "Car Fleet", "Medium", "target:int position:ints speed:ints",
    "n cars drive along a one-lane road to mile target. Car i starts at position[i] and drives at speed[i]. A car cannot pass another one. When it catches up, both continue as one fleet at the slower speed. A car that catches a fleet exactly at target counts as part of it. Return how many fleets arrive.",
    "the number of fleets",
    ["1 <= n <= 1000", "0 <= position[i] < target <= 10^6", "1 <= speed[i] <= 10^6", "All positions are distinct."],
    [(10, [6, 2, 8], [2, 4, 1]), (20, [5], [3])],
    fleet_case,
)
def car_fleet(target, position, speed):
    fleets, last = 0, (0, 1)
    for p, s in sorted(zip(position, speed), reverse=True):
        # compare arrival times as fractions
        if (target - p) * last[1] > last[0] * s:
            fleets += 1
            last = (target - p, s)
    return fleets


@problem(
    "Largest Rectangle In Histogram", "Hard", "heights:ints",
    "Given an array heights of bar heights where every bar has width 1, return the area of the largest rectangle that fits inside the histogram.",
    "the largest area",
    ["1 <= heights.length <= 1000", "0 <= heights[i] <= 10^4"],
    [([3, 1, 4, 5, 2],), ([6],)],
    lambda k: (ints(k, 0, 40),),
)
def largest_rectangle(heights):
    best, stack = 0, []
    for i, h in enumerate(heights + [0]):
        while stack and heights[stack[-1]] >= h:
            top = heights[stack.pop()]
            width = i - stack[-1] - 1 if stack else i
            best = max(best, top * width)
        stack.append(i)
    return best
