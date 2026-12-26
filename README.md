# nexa-demo — NEXA v2.0 in action

**NEXA is a small, fast native language with a declarative UI.**
No type annotations, no semicolons, no interpreter: `ilico build` compiles to
native machine code for x86-64 Linux, ARM Linux, Windows x86-64, Intel
Mac, and Apple Silicon Mac. This repo proves it — eight small programs,
plus benchmarks measured on this machine (the benchmark numbers below are
historical, measured with nexa 1.1.0).

## The demos

| Demo | What it proves |
|------|----------------|
| [01-hello](01-hello/) | Hello world + arithmetic — the 30-second first taste |
| [02-fibonacci](02-fibonacci/) | Recursive `fib(30)` = 832040 — native speed (14.8 ms) |
| [03-arrays](03-arrays/) | Array literals, indexing, `len()`, sum + bubble sort |
| [04-structs](04-structs/) | Structs, field assignment, a physics step, distance |
| [05-ui-counter](05-ui-counter/) | Declarative UI: state, text, buttons — a counter app |
| [06-ui-calculator](06-ui-calculator/) | Declarative UI: a working calculator (7+8=15, 9*6=54, 5/0=0) |
| [07-combined](07-combined/) | Import + overloading + structs together: a vector-math library |
| [08-todo](08-todo/) | UI 1.6 killer demo: persistent todo app — list, tabs, scroll, styling |

Each demo is its own NEXA project (`ilico.toml` + `src/main.nexa`) with a short
README saying what it proves and what output to expect.

## Run it

Install ilico 2.0.0 (the NEXA build/package tool) from the
[release](https://github.com/NEXA-New-Language/nexa/releases/tag/v2.0.0)
(or `./install.sh` in the compiler repo), then:

```sh
cd 02-fibonacci
ilico run
```

UI demos open a real window where GTK is available. Headless, they read
commands from stdin — see each demo's README (e.g. `click Increment`).

## Benchmarks

Measured with [`benchmarks/run-benchmarks.py`](benchmarks/) (nexa 1.1.0,
best of 5 runs, full process time, outputs verified to match Python):

| Benchmark | NEXA | Python | NEXA faster by |
|-----------|------|--------|----------------|
| fib(30), recursive | 14.8 ms | 162.2 ms | 11.0x |
| array sum + sort | 1.1 ms | 25.8 ms | 24.5x |
| struct step | 1.0 ms | 25.4 ms | 25.2x |
| float loop (10M iters) | 12.1 ms | 768.8 ms | 63.8x |
| string build (10k appends) | 0.8 ms | 28.3 ms | 33.3x |

Build time (fib, `nexa build --release`, best of 3): **32.5 ms**.

These match the earlier language-battle numbers in the
[NEXA-org benchmarks doc](https://github.com/NEXA-New-Language/NEXA-org/blob/main/docs/benchmarks.md)
— re-measured here, not copied. (The tiny array/struct cases are mostly
process startup: ~1 ms for NEXA vs ~25 ms for Python. The compute proofs are
fib and the float loop.)

## The NEXA family

- [nexa](https://github.com/NEXA-New-Language/nexa) — the compiler repo (the tool is `ilico` since v2.0.0; v1.x users: rename `nexa.toml` to `ilico.toml`, there is no `nexa` command in v2)
- [NEXA-org](https://github.com/NEXA-New-Language/NEXA-org) — docs and language spec
- [NEXA-Grammar.doc](https://github.com/NEXA-New-Language/NEXA-Grammar.doc) — the grammar, taught step by step
- [NEXA Studio](https://github.com/NEXA-New-Language/NEXA-Studio) — the IDE
- [Ncode](https://github.com/NEXA-New-Language/Ncode) — AI translation between NEXA and other languages
- [Website](https://nexa-new-language.github.io/) — the official site
