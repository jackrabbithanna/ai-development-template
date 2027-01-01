# Project settings

This file holds the project's standing rules. The [setup prompt](setup-prompt.txt) fills it from the repository and the user's choices. Keep these rules here so a new run cannot inherit outdated copies.

## Project

- **Purpose and users** — To establish.
- **Runtime, supported versions and platforms** — To establish.
- **Repository instructions and design references** — Link the relevant files and headings.
- **Allowed edits and protected areas** — Name the source, tests, user documentation and build files a package may change. Call out generated files, data, migrations and version policy.
- **Conventions** — Record the build registration, architecture, compatibility, accessibility and translation rules that apply.
- **Working environment** — Record the working directory, scratch space, isolation, time limits and any special test fixtures. Use paths relative to the project.

## Safety rules

The user's own words where possible. Every agent is bound by them and no brief may relax them. Setup asks for these rules.

- To establish. Examples are data that must never be opened, processes that must never be stopped and accounts that must never be used.

## People and agents

Use a lead and a separate builder for every package. The lead reviews every change. A fresh read-only reviewer is required for L packages and optional for S and M. The [agent brief](agent-brief.md) gives the common safeguards.

- **Builder model** — Tool default.
- **Reviewer model** — Tool default.
- **Model requirements** — None. The [run instructions](lead-prompt.md#choose-models-by-role) can override either default independently.
- **Sensitive changes** — Always get an independent review, whatever their size. By default these are changes to permissions or security, work where two writers can collide, and migrations that rewrite or remove stored data. Name a stronger reviewer model here if you want one for these alone.
- **Additional limits** — No extra permissions granted.
- **Private data, network and paid services** — Use synthetic fixtures and local substitutes. Any exception needs explicit scope, who may use it, a spending limit where relevant and an end condition. Never store credentials here.

## Git and delivery

| Choice | Current rule |
| --- | --- |
| Mode | **Manual**. Leave changes unstaged. No commits or pushes. |
| Branch | Work in the current checkout. No branch creation or switching. |
| Development plans | Update these pages locally. Leave their Git handling to the user. |
| Commit style and remote | Unconfigured. |
| CI and pull requests | Unconfigured. Do not assume any checks run remotely. |
| Integration | Merges, releases and version changes remain with the user. |

Setup can select **manual**, **local commits** or **commit and push**. Only the lead may use a configured Git action. Record the user's choice and date, the branch policy, the remote if any, and whether plan files belong in commits. In a project without Git use manual mode.

## How checks run

This section owns test selection and commands for every run. Fill it from verified project commands. Mark unavailable coverage explicitly. An empty field gives no evidence that a check passed.

| Check | Who and when | Command or exact procedure | Expected result |
| --- | --- | --- | --- |
| Start or smoke check | During setup and as needed | To establish | To establish |
| Package proof | Builder, after changes | How to select new, changed or affected tests | At least one relevant assertion or direct observation |
| Fixed checks | Lead, on the reviewed changes | To establish | To establish |
| Broader regression checks | Set owner and frequency | Local command or CI jobs and how to inspect them | To establish |
| End of run or step | Set owner and scope | Integration, platform or manual checks | To establish |

### Additional checks by change

Give each recurring trigger a short name. For example, a `schema` trigger might run an upgrade test against an old fixture. Keep only triggers this project uses.

| Trigger | When it applies | Owner and check |
| --- | --- | --- |

### Check policy

- **During a package** — Run a test if the package wrote it, changed it or probably broke it, or if it is one of the fixed checks. Leave the rest to the wider run. After a fix repeat affected checks. Reuse valid results from the same revision. Specify any deliberate repetition and time budget here.
- **Finding tests the change probably broke** — For Python, [tools/affected_tests.py](tools/README.md) names them from the diff. For other languages record a command or search that does the same.
- **Fast checks first** — Run lint and type checks before tests and stop if they fail.
- **Wider coverage** — Assign it to an actual local or CI run. If CI is used, say what starts it, which results are required and whether independent work may proceed while it runs. Otherwise verify locally or record a specific manual check. Record how long a wider run takes and whether a red result on a working branch is acceptable while a fix is made.
- **Known failures** — Compare with the [baseline](baseline.md). Investigate new failures. Document any accepted exception, its owner and scope.
