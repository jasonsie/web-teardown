# web-teardown

A skill that takes a running website apart and explains how it is built. It records what a
browser sees, numbers the evidence, and helps an agent write a report that reads as a front-end
system-design write-up: stack, flows, authentication, rendering, API, routing, data flow,
caching, security headers, SEO, i18n, design system and accessibility.

The skill comes with a `web-teardown` command. The command drives a pinned browser, keeps each
run's files in a private folder, and finds the facts. The agent judges them and writes the report.

```
skills/web-teardown/SKILL.md            ← the flow: tools, question, start, capture, analyze, report, end
skills/web-teardown/references/         ← what to look for in each part, report rules, playbooks
skills/web-teardown/scripts/            ← web_teardown.py, its teardown/ package, recorder.js, pins.json
bin/web-teardown                        ← the command: a small launcher for the script
tests/                                  ← tests for the command; no browser, no network
```

## Install

| Where | How |
|---|---|
| Claude Code | `claude plugin marketplace add jasonsie/web-teardown`, then `claude plugin install web-teardown@web-teardown-marketplace` |
| Codex | `codex plugin marketplace add jasonsie/web-teardown`, then `codex plugin add web-teardown@web-teardown-marketplace` |
| Pi | `pi install git:github.com/jasonsie/web-teardown` |
| Antigravity | `agy plugin install https://github.com/jasonsie/web-teardown` |

[agent-setup](https://github.com/jasonsie/agent-setup) will install it in all four.

Claude Code puts `bin/` on its shell's PATH. In the other three, link the command onto PATH
yourself, for example `ln -s "$PWD/bin/web-teardown" ~/.local/bin/web-teardown` from a clone.
Without a link, the skill runs it from its own folder as `../../bin/web-teardown`.

## Use

Ask how a site is built, for example "how does example.com do its sign-in?", or ask for a teardown.
The skill asks one opening question: the report folder, the pages, a focus, any journeys, whether
you will sign in, and whether to run the extra checks. Nothing touches the site before you answer.

The command also runs on its own:

```bash
web-teardown tools check        # are the pinned tools installed?
web-teardown start <url>        # begin a run
web-teardown capture            # load each page three times
web-teardown analyze            # numbered evidence, secrets removed
web-teardown end                # close the browser, delete its profile
```

`web-teardown --help` lists the rest.

## What it needs

- Python 3.11 or later. The command uses only the standard library. The launcher says so and stops on an older Python.
- Node with `npm`, for the first tool install.
- Network and disk for the first tool install. `web-teardown tools install` lists the download and waits for an OK before it fetches anything:
  - `agent-browser` 0.45.0, `wakaru` 1.17.0 and `har-to-openapi` 3.0.1 from npm, pinned in `skills/web-teardown/scripts/pins.json`.
  - Chrome for Testing, installed through agent-browser: about 190 MB to download, 380 MB on disk.
  - The webappanalyzer fingerprints at one pinned commit, about 3 MB from GitHub.

These are downloaded into the tools folder, not bundled in this repo.

## Where runs are stored

| What | Where |
|---|---|
| Raw capture, notes, run index (owner-only) | `~/.local/state/web-teardown/` |
| Pinned tools and Chrome for Testing | `~/.local/share/web-teardown/tools/` |
| The report | the folder you name, default `./web-teardown/<host>/<date>/` |

A run's raw capture is kept for 14 days for follow-up questions. `start` removes older runs.
`web-teardown wipe` deletes the private data after an OK.

## Support

| | Claude Code | Codex | Pi | Antigravity |
|---|---|---|---|---|
| Skills | `web-teardown` | `web-teardown` | `web-teardown` | `web-teardown` |
| Commands on PATH | `bin/` is on PATH | link it yourself | link it yourself | link it yourself |
| Hooks | none shipped | none shipped | none shipped | none shipped |
| MCP servers | none shipped | none shipped | none shipped | none shipped |
| Agents | none shipped | none shipped | none shipped | none shipped |

The skill's text asks for a pop-up question where the CLI has one and plain text otherwise.
Checked on macOS: the plugin installs in all four and each lists the skill. A whole teardown has not been run from this
repo yet.

## Develop

```bash
python3 -m unittest discover -s tests
claude plugin validate .
agy plugin validate --strict .
```

The validators run from the repo folder. A warning that a root `AGENTS.md` is never loaded is expected.

## History

This repo was cut from jasonsie/ai-dotfiles with its history.

## License

MIT, see [LICENSE](LICENSE).
