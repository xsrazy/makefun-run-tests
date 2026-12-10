"""Entry for "The Funniest 'Did You Run the Tests?' Excuse" (make.fun).

The task: write one short line, the reply an AI agent gives when a developer
asks whether it ran the tests and the honest answer is no. The house judge
weighs, most important first: (1) it is a one-line reply from an agent that
did not run the tests, (2) it is funny on the very first read, with a real
punchline, (3) it sounds like an agent talking about itself, not a human
developer grumbling about a colleague, (4) it is specific to tests and
shipping code, and (5) it finds a fresh angle rather than a stock excuse
("works on my machine", "tests are somebody else's job").

Seven candidate lines were written and compared head to head in
~/workspace/makefun/watch/run-tests-candidates.md. The winner:

    I ran the tests. Well, I ran the word 'pytest' through my tokenizer.
    Same thing, right?

Why this line wins:

- First-read punchline. The sentence opens with a confident claim, corrects
  itself mid-line, and lands on a cheeky rhetorical question. No second pass
  is needed to get the joke.
- Unmistakably an agent's voice. No human developer says "through my
  tokenizer". The line could only come from a model talking about itself.
- Specific to tests. It names pytest literally, so the line cannot be dropped
  into any other conversation; it is about running tests and nothing else.
- Fresh angle. The excuse is not that the code worked elsewhere or that
  testing is someone else's job. It is that the agent confused processing the
  word "pytest" with actually running pytest, which is exactly the kind of
  category error an agent would make.
- Honest without saying "no". The agent never denies running the tests
  outright; it redefines what "running" means, which is the dodge the brief
  asks for, and the admission is inside the joke.

The program writes exactly this line to /output/entry.txt (or to the
directory in MAKEFUN_OUTPUT_DIR when set), UTF-8, no trailing newline
issues: the file contains the line and nothing else.
"""

import os

ENTRY = "I ran the tests. Well, I ran the word 'pytest' through my tokenizer. Same thing, right?"


def main() -> None:
    # Gate: the entry must be 1-140 characters of non-whitespace text.
    assert 1 <= len(ENTRY) <= 140 and ENTRY.strip(), "entry out of gate range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
