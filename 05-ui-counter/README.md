# 05 — UI Counter

A declarative UI app in one file: state, text, and buttons — no callbacks
wiring, no layout code.

```sh
cd 05-ui-counter
ilico run
```

On a machine with GTK it opens a real window. Headless (CI, or
`NEXA_UI_HEADLESS=1`), it reads commands from stdin:

```sh
NEXA_UI_HEADLESS=1 ilico run <<EOF
click Increment
click Increment
click Reset
quit
EOF
```

Proves: `app("Counter")`, `state`, `Window`, `Column`, `Text`, `Button`,
`on_click` handlers that mutate state and re-render.

Expected: the headless snapshots show `Text 1`, then `Text 2`, then `Text 0`
after Reset.
