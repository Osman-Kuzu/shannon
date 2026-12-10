"""shannon

A distribution's uncertainty is easy to mis-scale. shannon returns Shannon entropy in bits.

Standard library only. No network calls.
"""
import math

def shannon(ps):
    if not ps or any(p < 0 for p in ps) or abs(sum(ps) - 1.0) > 1e-9:
        raise ValueError("ps must be a probability distribution")
    return -sum(p * math.log2(p) for p in ps if p > 0)

def main():
    print(shannon([0.5, 0.5]))
    print(shannon([1.0, 0.0]))


if __name__ == "__main__":
    main()
