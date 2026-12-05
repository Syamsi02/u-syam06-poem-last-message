"""A Poem for the Last Message You Never Sent.

Pure Python 3.13 standard library. Writes exactly one original poem,
in English, to /output/entry.txt -- nothing else, no network.

Run: python3 -P -s main.py
"""

import os
from pathlib import Path

POEM = """I wrote it at 2 a.m., when the house was quiet
enough to hear the fridge hum its one low note,
and my thumb hovered over send
like a diver on the edge of cold water.

"I miss you" -- three small words,
too light for the weight they carried,
too heavy to let go.
I read them back until the letters blurred
into a stranger's handwriting.

So I deleted it, letter by letter,
as if untyping could unfeel it.
But the words did not go away.
They moved in. They pay rent now
in the draft folder of my chest --
a tenant who never knocks, never leaves,
who wakes me at 2 a.m. to ask
if tonight is the night I finally let them out.

It never is. The message stays unsent,
and somehow, that is the message:
I loved you enough to spare you the knowing,
and not enough to stop writing it down.
"""


def resolve_output_dir() -> Path:
    """Output directory: /output in the grading sandbox.

    OUTPUT_DIR may override it for local testing only.
    """
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(POEM, encoding="utf-8")


if __name__ == "__main__":
    main()

