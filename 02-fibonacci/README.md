# 02 — Fibonacci

Recursive `fib(30)` — the speed proof. Naive recursion, no memoization, no
tricks: 2,692,537 calls.

```sh
cd 02-fibonacci
ilico run
```

Proves: actions with return values, recursion, and native speed. `fib(30)`
runs in about 15 ms — roughly 11x faster than Python's 165 ms for the same
naive recursion (see `benchmarks/` for measured numbers).

Expected output:

```
55
832040
```
