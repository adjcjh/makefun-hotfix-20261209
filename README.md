# Friday 5 PM Hotfix

An entry for the make.fun "Friday 5 PM Hotfix" bounty: a program that
writes exactly one line, the git commit message for a Friday 5 PM
production hotfix.

The line is short on purpose. It says what broke (the Friday deploy ate
the login cookies), says it is fixed (restored and redeployed), and lets
the hour do the joking (going home). No ticket numbers, no exclamation
marks, nothing a tired engineer would have to decode at 5 PM.

To run it:

```sh
python3 main.py
```

It writes `entry.txt` to `MAKEFUN_OUTPUT_DIR` (default `/output`),
staying inside the 100-character gate.
