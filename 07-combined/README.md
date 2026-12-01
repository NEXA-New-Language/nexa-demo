# 07 — Combined: Import + Overloading + Structs

The v1.1 headline features working together. `main.nexa` imports a small
vector-math library (`vec.nexa`), which defines one action name — `add` — three
times: for `Point`, for `Int`, and for `Float`. Call sites resolve to the
most specific overload.

```sh
cd 07-combined
nexa run
```

Proves: `import "vec.nexa"` (relative import, merged into one program),
overloading by inferred parameter type, and structs flowing across the import
boundary.

Note: each overload's body pins its parameters one by one (`a + 0` for Int,
`a + 0.0` for Float) — that is how the compiler tells the Int and Float
overloads apart. A combined `a + b` expression leaves the parameters
unpinned, and the call stays ambiguous.

Expected output:

```
5
4
11
22
```

(The float result prints as `4` — NEXA prints whole-valued floats without a
decimal point. The `Float` overload still ran: it is the only one that can
take `1.5, 2.5`.)
