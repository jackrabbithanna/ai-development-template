# Worked example — Step 1 of a task list CLI

This fictional plan shows a run paused at a checkpoint. Its IDs, commands and results are illustrative. Ignore this page when numbering or building real steps.

**Plan** — The user approved the three packages on 2026-03-05.  
**Prerequisites** — None.  
**Working context** — Manual Git mode. Local Python tests. No CI.

## What the user asked for

"I only want to see the first five open tasks when I check my list in the morning."

A person can run `tasks list --open --limit 5`. Existing scripts get the same output as before when they omit the option. There is no new default limit.

## What the source has today

`tasks/cli.py` parses `list`. In `tasks/query.py`, `select_tasks` filters closed items and sorts by due date with a stable tie-breaker. The CLI then prints every match. Limiting raw rows would hide open tasks behind closed ones.

## Decisions and open questions

| Date | Question | Answer and reason | Owner |
| --- | --- | --- | --- |
| 2026-03-04 | Should zero mean unlimited? | Reject zero. Omitting the flag already means unlimited. | User |
| 2026-03-05 | Where should the limit apply? | After filtering and sorting, so the first five match today's output. | User |
| Open | Can someone recover from an invalid value? | Try the error before publishing examples. | User at stop A |

## How it works

The CLI validates a positive integer and passes it to the query. An invalid argument exits with status 2 before the store opens. The query keeps the existing ordering and returns at most the requested number of items.

## Packages in build order

| ID | Working result | Needs | Size | State |
| --- | --- | --- | --- | --- |
| [WP-01](#wp-01) | Limit filtered results in the query | None | S | done |
| [WP-03](#wp-03) | Expose the option and help text | WP-01 | M | done |
| [Stop and look A](#stop-and-look-a) | Try the error message | WP-03 | — | pending |
| [WP-02](#wp-02) | Publish a tested example | WP-03, A | S | planned |

The first draft combined the query and the CLI. The split added WP-03 after WP-02 already had an ID. The first build request was **Build step 1 from WP-01 through WP-03, then stop.** It covered two packages.

### WP-01

**Build** — Add an optional limit to `select_tasks`.  
**Read** — The ordering decision above and `tests/test_query.py`.  
**Touch and reuse** — `tasks/query.py` and its tests. Keep the existing sort.  
**Leave out** — Argument parsing and formatting.  
**Prove** — Closed tasks before open ones, tied dates, fewer than N results and an omitted limit. No extra triggers. Full suite at WP-02.  
**Done when** — `python -m unittest tests.test_query` shows limited results equal the first N of the corresponding unlimited query.

**As built** — 2026-03-06, working tree. The lead caught a slice before filtering. The builder moved it after the sort and added a regression case. Baseline entry for WP-01 records 8 passing tests.

### WP-03

**Build** — Accept `--limit N` and explain it in `list --help`.  
**Read** — The zero decision and the existing parser errors in `tasks/cli.py`.  
**Touch and reuse** — Reuse `positive_count` in `tasks/cli.py`. Add command tests in `tests/test_cli.py` and update the flag reference in `docs/cli.md`.  
**Leave out** — Saved preferences and pagination.  
**Prove** — Check omitted, valid, zero, negative and nonnumeric input. The `help` trigger checks the command reference. Full suite at WP-02.  
**Done when** — In the fixture below, `tasks list --open --limit 2` prints B and C. Invalid input writes an error to stderr, returns 2 and never reads storage.

**Review focus** — The parser and query must agree on an omitted limit. Older scripts rely on the default.

**As built** — 2026-03-06, working tree. The lead checked the error path and help text and requested an independent review of script compatibility. The reviewer found no change to output when the flag was omitted. Baseline entry for WP-03 records 5 passing command cases and the help check.

### WP-02

**Build** — Publish the morning-list example and check the entire command against a disposable store.  
**Read** — Feedback at A and `docs/cli.md`.  
**Touch and reuse** — `docs/cli.md` and `tests/test_examples.py` using the existing temporary store fixture.  
**Leave out** — New flags.  
**Prove** — Replay both commands in the guide. Run the `help` trigger and the local full suite.  
**Done when** — The example matches stdout exactly, the unlimited command still prints every matching task and `python -m unittest discover` passes.

## Stop and look A

Use a disposable list ordered A, B, C, D by due date. Close A.

1. Try `tasks list --open --limit 2`. Expect B and C in that order.
2. Try `tasks list --limit 0`. Expect an error saying the count must be positive.

Would you know how to get the full list from that message? The answer determines whether to revise the wording before WP-02.

## What must hold

| Requirement or risk | Package | Proof |
| --- | --- | --- |
| Closed rows never consume the limit | WP-01 | Filter regression and trial A |
| Bad input leaves storage alone | WP-03 | Parser test with a store that fails if opened |
| Existing scripts see unchanged output | WP-02 | Unlimited example compared with the original fixture |

## Left out

A persistent preference is a possible later step. It would change the behavior of existing scripts.

## Handoff

- **Where we are** — 2026-03-06. Manual Git mode, no CI. WP-01 and WP-03 are done.
- **The tree** — Both packages are unstaged in the same checkout. Keep both. Their own tests passed after the last edit. The full suite has not run since WP-01 began.
- **Next** — Record the user's observations at A. If accepted, resume with **Build step 1, WP-02 only, then stop.**
- **Read for it** — WP-02 above, `docs/cli.md` and the store fixture in `tests/test_examples.py`.
- **Waiting for the user** — Stop and look A.
- **Not confirmed** — Whether any existing script reads the text of `list --help`.
