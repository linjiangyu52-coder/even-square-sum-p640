#!/usr/bin/env python3.13
"""Sum the squares of the even integers in one line of input.

Angle: parity straight from the raw bytes.  In ASCII the digit
characters '0'..'9' are codes 48..57, so a digit's own parity is the
low bit of its byte: ``token[-1] & 1`` is 0 exactly for even digits.
That makes the even/odd test a single integer operation on the last
byte of each whitespace-separated token, with no decoding and no
conversion of the (possibly thousand-digit) odd values at all.  Only
even tokens are passed to int(), whose arbitrary precision keeps
every square and the running total exact -- no float is involved.

The make.fun grader for this bounty does not use stdin/stdout: it
puts each test's line in the single file under /input and reads the
answer from the matching file under /output.  When no such input
file exists (local runs), the program falls back to reading standard
input and printing, so the same file can be exercised by hand.
"""

import os
import sys


def even_square_sum(data: bytes) -> int:
    """Return sum(x*x for x in ints(data) if x is even), exactly.

    A leading minus sign never affects parity, and zero is even (its
    square contributes nothing), so both need no special casing: the
    last byte of every token is a decimal digit.
    """
    total = 0
    to_int = int  # local binding: this loop is the hot path
    for token in data.split():
        if not token[-1] & 1:  # last digit byte is even -> value even
            value = to_int(token)
            total += value * value
    return total


def grader_input() -> tuple[bytes, str] | None:
    """Return (contents, output path) for the grader's test file.

    The input directory comes from MAKEFUN_INPUT_DIR when set, else
    /input.  Exactly one *.in file is expected there; the answer goes
    to the same stem under the output directory (MAKEFUN_OUTPUT_DIR
    when set, else /output).
    """
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    try:
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    except OSError:
        return None
    if len(names) != 1:
        return None
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return data, os.path.join(out_dir, name[:-3] + ".out")


def main() -> int:
    found = grader_input()
    if found is None:
        # Local use: one line (or the whole stream) from stdin.
        data = sys.stdin.buffer.read()
        sys.stdout.write(str(even_square_sum(data)) + "\n")
        return 0
    data, out_path = found
    answer = str(even_square_sum(data)) + "\n"
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="ascii") as fh:
        fh.write(answer)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
