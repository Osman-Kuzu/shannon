# shannon

Shannon entropy in bits. `H = -sum(p * log2(p))`, skipping bins where `p` is 0.

```python
import shannon

shannon.shannon([0.5, 0.5])  # 1.0
shannon.shannon([1.0, 0.0])  # 0.0
```

`python shannon.py` prints:

```
1.0
-0.0
```

The second line is `-0.0` because the certain bin is skipped and the float sign comes from the leading minus on an empty sum. The test checks it with `assertAlmostEqual` against `0.0`.

## What it does

A fair coin is 1 bit. A certain outcome is 0. The input has to be a distribution: no negative bin, and the values must sum to 1 within `1e-9`. `[0.2, 0.2]` fails that check.

## Run the tests

```
python -m unittest test_shannon.py
```

## Limits

One distribution, in bits. No cross entropy against a second distribution and no running entropy over a stream. Both are unchecked in `ROADMAP.md`. Standard library only.

MIT.
## Arguments

```
python shannon.py 0.5 0.5
```

```
1.0
```

No arguments still prints both examples above.

`cross_entropy(p, q)` is `-sum(p * log2(q))` in bits. Two fair coins score `1.0`. `q` has to be strictly positive.
