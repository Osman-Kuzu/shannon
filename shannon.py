"""shannon

A distribution's uncertainty is easy to mis-scale. shannon returns Shannon entropy in bits.

Standard library only. No network calls.
"""
import math

import sys

def shannon(ps):
    if not ps or any(p < 0 for p in ps) or abs(sum(ps) - 1.0) > 1e-9:
        raise ValueError("ps must be a probability distribution")
    return -sum(p * math.log2(p) for p in ps if p > 0)


def cross_entropy(p, q):
    if not p or len(p) != len(q) or any(x < 0 for x in p) or any(x <= 0 for x in q):
        raise ValueError("ps must be a probability distribution")
    if abs(sum(p) - 1.0) > 1e-9 or abs(sum(q) - 1.0) > 1e-9:
        raise ValueError("ps must be a probability distribution")
    return -sum(pi * math.log2(qi) for pi, qi in zip(p, q) if pi > 0)


def main():
    if len(sys.argv) > 1:
        try:
            ps = [float(a) for a in sys.argv[1:]]
            print(shannon(ps))
        except (ValueError, IndexError):
            sys.stderr.write("usage: python shannon.py P ...\n")
            raise SystemExit(2)
        return

    print(shannon([0.5, 0.5]))
    print(shannon([1.0, 0.0]))



if __name__ == "__main__":
    main()
