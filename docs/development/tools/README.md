# Tools

Scripts the process uses. Both need only Python 3.9 or later and Git, and neither changes the project. Add your own here when you use one twice. Delete what does not suit the project.

## affected_tests.py

**For Python projects.** Names the existing tests that a change has probably broken, so a builder can run those and leave the full suite to a wider run. It reads files and runs nothing.

```sh
python3 docs/development/tools/affected_tests.py                 # uncommitted changes
python3 docs/development/tools/affected_tests.py --keep wp-07    # before a round of fixes
python3 docs/development/tools/affected_tests.py --since wp-07   # only what the fixes changed
python3 docs/development/tools/affected_tests.py A..B            # a past commit range
```

It looks in `src` and `tests`. Use `--source DIR`, more than once if needed, and `--tests DIR` for other folders. It prints a `pytest` or `unittest` command, chosen from the project's settings or with `--runner`.

It recognizes tests that quote changed text, call a function whose arguments changed, use a stand-in object without a newly read attribute, or name a changed constant or function. **It misses effects that reach a test only through other code,** so a clean result proves nothing. In the project it was written for, it named at least one of the failing tests in four of five past cases where a change had broken existing tests. Try it on a few of your own past failures before you rely on it.

## session_report.py

**For Claude Code.** Shows minutes, models, tokens and context summaries for each package, read from the session logs on this computer.

```sh
python3 docs/development/tools/session_report.py --list
python3 docs/development/tools/session_report.py                 # the newest session with subagents
python3 docs/development/tools/session_report.py --part WP-07    # one package, across sessions
```

It finds packages by the subagent descriptions, which start with a role and an ID such as `Build WP-07 import preview`. Add `--checks 'REGEX'` with the lead's usual check command to count its time. The log format is internal to Claude Code and can change, so treat an odd figure with suspicion.
