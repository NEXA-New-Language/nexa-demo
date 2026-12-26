# Benchmarks

`run-benchmarks.py` builds the NEXA demo programs once with
`ilico build --release`, then times the built binaries against equivalent
Python programs. Best of 5 runs each, full process time (including
interpreter/startup). The script also verifies the NEXA and Python outputs
match before timing, and fails loudly if they don't.

```sh
python3 run-benchmarks.py
```

## Measured results (historical: nexa 1.1.0, this machine, best of 5)

| Benchmark | NEXA | Python | NEXA faster by |
|-----------|------|--------|----------------|
| fib(30), recursive | 14.8 ms | 162.2 ms | 11.0x |
| array sum + sort | 1.1 ms | 25.8 ms | 24.5x |
| struct step | 1.0 ms | 25.4 ms | 25.2x |
| float loop (10M iters) | 12.1 ms | 768.8 ms | 63.8x |
| string build (10k appends) | 0.8 ms | 28.3 ms | 33.3x |

Build time (fib, `nexa build --release`, best of 3): **32.5 ms**.

These line up with the earlier language-battle numbers in
[NEXA-org/docs/benchmarks.md](https://github.com/NEXA-New-Language/NEXA-org/blob/main/docs/benchmarks.md)
(fib 15.0 ms vs Python 164.8 ms, float loop 12.0 ms, build time 31.5 ms) —
same profile, re-measured here instead of copied.

## Reading the numbers honestly

- The `array sum + sort` and `struct step` workloads are tiny (5 elements,
  one step), so their times are mostly process startup: NEXA starts in ~1 ms,
  Python in ~25 ms. The gap is real, but it is a startup gap, not a compute gap.
- `fib(30)` and the `float loop` are the compute proofs: 2.7M recursive calls
  and 10M float iterations, where NEXA's native code is 11x and 64x faster.
- `string build` shows the capacity-based strings and in-place append:
  10,000 appends in under a millisecond.
