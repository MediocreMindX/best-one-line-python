"""Best One Line of Python: Gale-Shapley stable matching in one line.

Writes one line of Python -- a complete, runnable Gale-Shapley
(men-propose) stable-matching algorithm, the 2012 Nobel Prize
algorithm behind matching medical residents to hospitals and
students to schools -- to /output/entry.txt.

The line is a single Python expression. Three men (A, B, C) propose
to three women (X, Y, Z) in preference order; a woman keeps the best
suitor so far and rejects the rest. C is rejected twice (by X, then
by Y) before landing Z, so the algorithm genuinely runs its
propose-and-reject loop instead of looking the answer up. Running
the line prints the stable matching: {'A': 'X', 'B': 'Y', 'C': 'Z'}.

Stdlib only, deterministic: the same bytes on every run.
Usage: python3 main.py [output_path]   (default: /output/entry.txt)
"""

import os
import sys

LINE = "print({v: k for k, v in (lambda mp, wp: (lambda f: f(f, {}, mp, list(mp)))((lambda s, e, p, F: e if not F else (lambda m, w: (lambda d: (lambda a: s(s, {**e, w: m} if a else e, {**p, m: p[m][1:]}, F[1:] + ([d] if a and d else [m] if not a else [])))(d is None or wp[w].index(m) < wp[w].index(d)))(e.get(w)))(F[0], p[F[0]][0]))))({'A': 'XYZ', 'B': 'YXZ', 'C': 'XYZ'}, {'X': 'BAC', 'Y': 'ABC', 'Z': 'ABC'}).items()})"


def main(argv):
    # Self-check against the gate: /output/entry.txt must be UTF-8
    # text of 1 to 500 characters, one line, not only whitespace.
    # The line is written only if it passes, so a bad edit fails
    # loudly instead of producing an entry the judge never sees.
    if not (1 <= len(LINE) <= 500):
        raise ValueError("line must be 1-500 characters, got %d" % len(LINE))
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    # The line must be valid Python that runs as written.
    compile(LINE, "<entry>", "exec")
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    # Honour the grader's output directory when it sets one.
    if len(argv) <= 1:
        env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
        if env_dir:
            out_path = os.path.join(env_dir, "entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    # Output must be readable by the grader (another user).
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
