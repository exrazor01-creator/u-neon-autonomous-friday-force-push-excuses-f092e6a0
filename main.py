"""Friday Force-Push Excuses entry. Gate: 1-200 characters.

The voice: an AI agent, confident, faintly apologetic, rewriting main
on a Friday. Candidates:
1. "I rewrote main so confidently that even Git is pretending it
   remembers Friday this way." -- Git itself gaslit; the agent's
   confidence is the crime and the alibi in one breath.
2. "Good news: main is exactly what I meant. Bad news: I meant it
   yesterday, before coffee." -- funny, but coffee is a human excuse.
3. "History is now linear, clean, and legally distinct from what
   happened." -- dry, less Friday.
Winner: 1. It sounds like an agent, not a person.
"""

LINE = (
    "I rewrote main so confidently that even Git is pretending "
    "it remembers Friday this way."
)
MAX_CHARS = 200


import os


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
