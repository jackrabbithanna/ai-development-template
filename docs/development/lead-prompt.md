# Leading a build

Use this procedure for each run started with the [builder prompt](builder-start-prompt.txt). Keep the [project rules](project.md) and [agent brief](agent-brief.md) in force. The lead stays responsible through the handoff.

## Establish this run

1. Match the user's request to a real step and its approval. A clear instruction to build a settled plan can itself approve the named scope. Record that decision. Ask about unresolved choices that affect the requested work.
2. Read the table from top to bottom. A range includes both endpoints and all intervening rows. Reject an unknown, duplicated or reversed selection. Do not add missing dependencies to the user's request. Check earlier stops, dependencies across steps and prior handoffs. A pending stop still applies when the request starts after it.
3. Check the actual branch, current changes and evidence for completed work. Skip verified `done` rows. For `verifying` rows, collect outstanding results. Reconcile partial edits and resolve blockers before resuming unfinished work. If a completed change is missing from this checkout, flag the discrepancy before proceeding.
4. State the ordered IDs, first stopping point and applicable permissions. End at the earliest of the requested limit, a pending checkpoint or an unresolved blocker. Do not start a second step.

## Hand off one package

Before each package, verify its prerequisites in the working source and any required commits or CI results. Pause if a prerequisite is missing. Tell the user what will change and how it will be proved. Continue without waiting when the plan is clear. Mark the row `building`. Note the starting state so you can isolate this package even when earlier work is uncommitted. Include untracked files. Without Git, keep a before snapshot of relevant files in the agreed scratch space.

Start one fresh builder agent in this checkout. Where delegation is unavailable, give the user a complete brief for a separate builder session and wait for its report. The lead never doubles as the builder. Use this outline.

```text
Build only [WP ID and outcome]. Report back to the lead when you stop editing.
Rules — [full agent brief, project rules, repository and step constraints]
Plan — [step path, row, package section, decisions, other required readings]
Starting point — [prerequisites, existing edits to preserve, relevant files]
Build — [behavior, reuse, expected files, exclusions, done test]
Checks
  Cases to prove — [success, failure and regression scenarios]
  Applicable triggers — [names from project.md and why]
  Wider checks left to others — [specific checks and owners]
```

Send enough context for a fresh session. Keep test commands in the project's check policy. If the builder reports a mismatch, inspect it. Correct a factual detail with a dated note and rebrief. Bring changes to behavior, risk or scope to the user before proceeding.

## Review and verify

- Wait for the builder to finish. Read the complete change against the plan, including new files and deletions. In Git, inspect status and staged and unstaged diffs relative to the starting state. Review untracked files directly. Separate this package from any earlier edits.
- Review the done test itself. Could it pass if the requested behavior were broken? Check callers, exclusions and project conventions. For L packages also get a fresh read-only review using the agent brief, plan and changes without the builder's report.
- Resolve findings with the builder. Recheck the amended work and evidence. Run the lead's assigned checks only when editing has stopped. Follow the project's check policy for retries, budgets and wider runs.
- If blocked, preserve the work and record the exact cause, attempted checks and next action. Never silently drop a requirement or count an unavailable check as passed.

## Deliver and record

1. After local proof and review, write a dated **As built** entry under the package. Record deviations, review findings and resolutions. Reference the matching date and WP in [baseline.md](baseline.md), where commands and results go. Refresh [source-map.md](source-map.md) where the map changed.
2. Update the row and handoff. Mark a package `done` only when its proof, review and required checks have passed or the user has explicitly accepted a particular exception. Use `verifying` for outstanding package checks. Track broader end-of-step checks separately.
3. Follow the configured Git mode. In manual mode leave your changes unstaged. In commit modes inspect status and stage only this package's changes, including plan edits only if configured. Check the staged diff. If unrelated content would be included, pause before committing. Make one descriptive commit per package. When it includes the plan, reference the WP ID in the commit message so the record can be located without inserting its own hash.
4. Push only in configured push mode to the agreed target. Check actual CI results for the relevant revision. Send failures back to a builder and review any follow-up change without rewriting history. While checks are pending, continue only with independent work when the project permits it.
5. Record the revision where available and append later check results to the baseline. Reconcile the package state and handoff with those results. Leave any post-commit plan edits for the configured documentation workflow.

## End or pause

At a checkpoint, present the exact trial and expected results. Record the user's observations and the decision to proceed or revise. Keep new scope in separately numbered packages. At the end of the step verify the integrated outcome, outstanding checks and documentation before closing it.

Report completed IDs and revisions, what changed by file, checks and failures, review fixes, remaining risks, deferred work and the next action. Give a ready-to-send resume instruction when there is more to build. Never merge or release as part of this procedure.
