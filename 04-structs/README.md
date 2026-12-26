# 04 — Structs

Structs with fields, field assignment, and a tiny physics step: move a point
by a velocity vector, then measure the squared distance from the origin.

```sh
cd 04-structs
ilico run
```

Proves: `struct Point { x: Int, y: Int }`, struct literals, field read/write,
structs as action parameters, and struct literals as arguments. Structs are
reference values with refcounting, so `let q = p` aliases instead of copying.

Expected output:

```
3
4
25
```
