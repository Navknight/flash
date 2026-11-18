import random
import re

from .common import problem, size, word


def trie_case(k):
    ops = [f"insert {word(random.randint(1, 4))}"]
    for _ in range(size(k, 80)):
        ops.append(f"{random.choice(['insert', 'search', 'startsWith'])} {word(random.randint(1, 4))}")
    return (ops + ["search a"],)


@problem(
    "Implement Trie Prefix Tree", "Medium", "ops:ops",
    "Implement a prefix tree. 'insert w' adds a word, 'search w' tells if the exact word was inserted, and 'startsWith p' tells if any inserted word starts with p.",
    "true or false for every search and startsWith, one per line",
    ["1 <= ops.length <= 1000", "Words contain only lowercase English letters."],
    [(["insert card", "search car", "startsWith car", "search card"],), (["startsWith x"],)],
    trie_case,
)
def trie(ops):
    words, out = set(), []
    for op in ops:
        name, w = op.split()
        if name == "insert":
            words.add(w)
        elif name == "search":
            out.append([str(w in words).lower()])
        else:
            out.append([str(any(x.startswith(w) for x in words)).lower()])
    return out


def dictionary_case(k):
    ops = [f"addWord {word(random.randint(1, 4))}"]
    for _ in range(size(k, 80)):
        if random.random() < 0.5:
            ops.append(f"addWord {word(random.randint(1, 4))}")
        else:
            ops.append(f"search {word(random.randint(1, 4), 'abc..')}")
    return (ops + ["search ."],)


@problem(
    "Design Add And Search Words Data Structure", "Medium", "ops:ops",
    "Design a word dictionary. 'addWord w' adds a word. 'search w' tells if any added word matches w, where '.' in w matches any letter.",
    "true or false for every search, one per line",
    ["1 <= ops.length <= 1000", "1 <= w.length <= 25"],
    [(["addWord bad", "addWord dad", "search .ad", "search b.."],), (["search a"],)],
    dictionary_case,
)
def word_dictionary(ops):
    words, out = set(), []
    for op in ops:
        name, w = op.split()
        if name == "addWord":
            words.add(w)
        else:
            out.append([str(any(re.fullmatch(w, x) for x in words)).lower()])
    return out


def can_spell(board, w):
    rows, cols = len(board), len(board[0])

    def go(r, c, i, used):
        if not (0 <= r < rows and 0 <= c < cols) or (r, c) in used or board[r][c] != w[i]:
            return False
        if i == len(w) - 1:
            return True
        used = used | {(r, c)}
        return any(go(r + a, c + b, i + 1, used) for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0)))

    return any(go(r, c, 0, frozenset()) for r in range(rows) for c in range(cols))


def word_search_case(k):
    rows, cols = random.randint(1, 2 + k // 2), random.randint(1, 2 + k // 2)
    board = [word(cols, "abcd") for _ in range(rows)]
    return board, list({word(random.randint(1, 5), "abcd") for _ in range(size(k, 20))})


@problem(
    "Word Search II", "Hard", "board:chars words:strs",
    "Given a board of letters and a list of distinct words, return all words that can be spelled on the board. A word is built from horizontally or vertically adjacent cells, and one word cannot use the same cell twice.",
    "the words found, in sorted order on one line, or none",
    ["1 <= rows, columns <= 12", "1 <= words.length <= 100", "1 <= words[i].length <= 10"],
    [(["oath", "etae"], ["oat", "eat", "hat"]), (["ab"], ["ba", "aa"])],
    lambda k: (lambda b, w: (b, sorted(w)))(*word_search_case(k)),
)
def word_search_ii(board, words):
    return sorted(w for w in words if can_spell(board, w))


@problem(
    "Word Search", "Medium", "board:chars word:str",
    "Given a board of letters and a string word, return true if word can be spelled from horizontally or vertically adjacent cells without using the same cell twice.",
    "true or false",
    ["1 <= rows, columns <= 6", "1 <= word.length <= 15"],
    [(["flas", "xxch", "yzrd"], "flash"), (["aa"], "aaa")],
    lambda k: (lambda b, w: (b, w))([word(min(6, 1 + k), "ab") for _ in range(min(6, 1 + k // 2))], word(random.randint(1, 2 + k), "ab")),
)
def word_search(board, word):
    return can_spell(board, word)
