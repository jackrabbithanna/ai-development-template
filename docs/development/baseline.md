# Baseline and verification

## Before the first change

No checks recorded yet. Capture the date, starting revision or snapshot, local edits, environment and tool versions that affect the result. For a new project, state what can actually be run.

| Check and command | Result, counts and duration | Existing failures, skips or limits |
| --- | --- | --- |

Keep this snapshot intact. Distinguish a known failure by its test name and symptom. A new failure in the same file still needs investigation.

## Package and run results

Append concise evidence for each package and any later CI or integration result. Use a date and WP ID even without Git. Link durable logs when useful, omit secrets and include enough output to identify failures. Distinguish passed, failed, skipped, pending and never run.

| Date and WP or run | Revision or working snapshot | Commands, triggers and results | Failures, fixes or outstanding checks |
| --- | --- | --- | --- |

## Package times

One row per package or part, in minutes. The [lead](lead-prompt.md#measure-the-run) fills it in and the [process review](process-review-prompt.txt) reads it.

| WP | Build | Review | Fixes | Lead checks | Serious findings | CI passed first time |
| --- | --- | --- | --- | --- | --- | --- |

## Seen once

Failures that passed on a later run with no related change. Record the test, the symptom, where it ran and the date. A second sighting makes it a known fault to investigate.

| Test and symptom | Where and when |
| --- | --- |
