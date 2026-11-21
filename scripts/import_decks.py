# Downloads multiple choice questions from Open Trivia DB (CC BY-SA 4.0)
# and saves one deck per category in decks/, ready for the upload page.
#
# Usage: python3 scripts/import_decks.py
import json
import time
import urllib.request
from pathlib import Path
from urllib.parse import unquote

DECKS = {
    "computers": 18,
    "mathematics": 19,
    "science": 17,
    "geography": 22,
    "history": 23,
}
API = "https://opentdb.com"
MAX_CARDS = 150
# questions with a wrong answer in the database
WRONG = (
    "How many sovereign states are members of the United Nations?",
    "How many teeth does the average adult mouth have (except for wisdom teeth)?",
)
OUT = Path(__file__).parent.parent / "decks"


def get(path):
    time.sleep(6)  # the api allows one request every 5 seconds
    with urllib.request.urlopen(API + path, timeout=30) as res:
        return json.load(res)


def to_card(q):
    return {
        "prompt": unquote(q["question"]).strip(),
        "answer": unquote(q["correct_answer"]).strip(),
        "choices": [unquote(c).strip() for c in q["incorrect_answers"]],
    }


def download(category, token):
    cards = []
    amount = 50
    while len(cards) < MAX_CARDS:
        data = get(f"/api.php?amount={amount}&category={category}&type=multiple&encode=url3986&token={token}")
        if data["response_code"] == 0:
            cards += [to_card(q) for q in data["results"]]
        elif amount > 5:
            amount //= 2  # fewer questions left than we asked for
        else:
            break
    unique = {c["prompt"]: c for c in cards if c["prompt"] not in WRONG}
    return list(unique.values())[:MAX_CARDS]


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    token = get("/api_token.php?command=request")["token"]
    for name, category in DECKS.items():
        cards = download(category, token)
        text = json.dumps({"cards": cards}, indent=2, ensure_ascii=False)
        (OUT / f"{name}.json").write_text(text + "\n")
        print(name, len(cards))
