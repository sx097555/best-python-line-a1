#!/usr/bin/env python3
"""Best One Line of Python — make.fun bounty entry.

Three candidates were written and run, then compared pairwise on the
judge's criteria (surprising + useful, first-glance surprise, runs
as-is, compact):

  A. Quine (31 chars):  s='s=%r;print(s%%s)';print(s%s)
     Prints itself byte for byte. Maximum surprise, zero usefulness
     beyond the trick — loses on "useful".
  B. Bailey-Borwein-Plouffe pi (78 chars): the entry below.
     One expression computes pi to 14 digits from a formula almost
     nobody knows exists. Surprising AND genuinely useful, runs as-is.
  C. Primes to 100 (63 chars):
     print([i for i in range(2,100)if all(i%j for j in range(2,i))])
     Useful and compact, but the standard interview one-liner —
     obvious to any Python dev, lowest surprise.

Winner: B. It beats A on usefulness (it actually computes something
real) and beats C on surprise (the BBP digit-extraction formula is
not the obvious way to get pi). Verified output:
3.141592653589791 — correct to 14 decimal places.

Writes the chosen one-liner to /output/entry.txt.
"""

import os

ENTRY = "print(sum(1/16**k*(4/(8*k+1)-2/(8*k+4)-1/(8*k+5)-1/(8*k+6))for k in range(10)))"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")
    print(ENTRY)


if __name__ == "__main__":
    main()
