# Claude Code files

Optional. The process works with any agent. These files save the lead from repeating instructions in Claude Code. Install them after the development plan.

```sh
./setup.sh --claude-code "$HOME/Projects/my-project"
```

They go into the project's `.claude` folder, so they apply to that project alone. Start a new session to load them. The installer replaces nothing. If the project already has `.claude/settings.json`, merge the `hooks` entry by hand.

## Agents

| Agent | Role | Can edit files |
| --- | --- | --- |
| `package-builder` | Builds one package and makes its fixes | Yes |
| `package-reviewer` | Reviews the changes of one package | No edit tools |
| `package-mapper` | Compares a coming package with the source | Writes its map |

They add choices and change nothing else. A planning session in the same project works as before and can use the mapper too.

- **Models** — All three use `inherit`, the model the lead was started on. To set a default for a role, change `model` in its file to an alias such as `opus` or a full model ID. The lead can override it for one launch with an alias.
- **A stronger reviewer for sensitive changes** — Copy `package-reviewer.md` to a second name, set its `model`, and name it in `project.md` under "Sensitive changes". With `inherit` it follows the lead, which keeps an expensive model out of runs you start on a cheaper one.
- **Tools** — Each agent has only the tools listed in its file. Add an MCP tool there if a role needs it.

## Guard

`hooks/guard.py` refuses some commands when a **subagent** runs them, such as changing Git, `pkill`, `sudo`, installing system packages, publishing, or opening common credential files. The package agents also cannot edit `docs/development`. The lead and your own commands are never affected.

It catches forgotten rules. It is no sandbox, because it does not look inside scripts that an agent writes and runs. Adjust the lists at the top of the file, then try it.

```sh
python3 .claude/hooks/guard.py --try 'git stash'
```

It needs `python3` on the path.
