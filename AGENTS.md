# web-teardown

A plugin repo: one skill, its command and its tests.

## Layout

- `skills/web-teardown/`: the skill. `SKILL.md` is the flow, `references/` the detail, `scripts/` the command's code and `pins.json` its tool pins.
- `bin/web-teardown`: launcher for `scripts/web_teardown.py`. It finds the script through its resolved path, so a link to it works.
- `tests/`: unittest. No real `~/.local`, network or browser; tests use a temp `HOME`.
- `.claude-plugin/`, `.antigravity-plugin/`, `package.json`: manifests. Keep the version the same in all three.

## Verify

```bash
python3 -m unittest discover -s tests
claude plugin validate .
agy plugin validate --strict .
```

## Commits

- Subject `type(scope): outcome`, 72 characters at most.
- Under 300 changed lines, one concern, green on its own.
- Last paragraph: trailers `Why:`, `Scope:`, `Verified:`, then any `Co-Authored-By:`.
