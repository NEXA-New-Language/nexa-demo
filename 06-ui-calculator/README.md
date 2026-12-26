# 06 — UI Calculator

A working calculator — digits, `+ - * /`, `=`, `C` — built entirely from
declarative UI blocks and NEXA state. No event-loop code in sight.

```sh
cd 06-ui-calculator
ilico run
```

Headless check (`NEXA_UI_HEADLESS=1`), feed it button presses on stdin:

```sh
printf 'click 7\nclick +\nclick 8\nclick =\nquit\n' | NEXA_UI_HEADLESS=1 ilico run
```

Proves: a real, stateful app in NEXA's UI syntax — `Row` layout, four
operator buttons sharing one `stored`/`op` state machine, and division-by-zero
handled in the language (`5 / 0` shows `0`, never a crash).

Expected: `7 + 8 =` shows `15`; `9 * 6 =` shows `54`; `8 / 2 =` shows `4`;
`5 / 0 =` shows `0`.
