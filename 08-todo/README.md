# 08 — Todo (UI 1.6)

The killer demo for NEXA UI 1.6: a real little app in one declarative
file. Everything below was impossible in UI 1.0.

```sh
cd 08-todo
ilico run
```

Type a task, click **Add**, toggle it done, delete it, switch to the
**Stats** tab. Quit and run again — your todos are still there
(`todos.txt`, saved on every change, loaded at startup).

Headless (CI, or `NEXA_UI_HEADLESS=1`), it reads commands from stdin:

```sh
NEXA_UI_HEADLESS=1 ilico run <<EOF
type draft Buy milk
click Add
type draft Write code
click Add
click Toggle Buy milk
click Stats
click List
quit
