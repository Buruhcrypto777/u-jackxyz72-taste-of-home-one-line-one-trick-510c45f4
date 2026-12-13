"""Taste of Home: One Line, One Trick.

A tiny, deterministic entry for a make.fun one-liner bounty. Running this
module writes a single home-recipe line to ``entry.txt`` inside the
directory named by the ``OUTPUT_DIR`` environment variable (falling back
to ``/output`` when the variable is unset).

The whole recipe lives in one sentence, so the sentence has to do all the
work: name the dish, give away the one trick that makes it taste like
home, make the reader hungry, and land a small smile at the end. Here the
dish is Dad's tomato soup and the trick is patience with the tomato
paste -- frying it in butter long enough for its raw, tinny edge to cook
off and turn sweet and deep. The joke grows straight out of that trick:
four minutes of paste sizzling in foaming butter will set off almost any
kitchen smoke alarm, and Dad, being Dad, chooses to hear applause.

There is no randomness, no clock, and no input. Every run produces the
exact same bytes: the line, UTF-8 encoded, followed by one newline.
"""

import os

LINE = (
    "Dad's tomato soup: fry the tomato paste in foaming butter exactly "
    "4 minutes, till it sizzles brick-red and smells like summer, then "
    "stir in cream — he insists the smoke alarm is just applauding."
)


def main():
    """Write the recipe line to ``$OUTPUT_DIR/entry.txt``."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
