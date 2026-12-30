# Leading a build

Use this procedure for each run started with the [builder prompt](builder-start-prompt.txt). Keep the [project rules](project.md) and [agent brief](agent-brief.md) in force. The lead stays responsible through the handoff.

## Establish this run

Read the `THIS RUN` block in the [builder prompt](builder-start-prompt.txt) or the user's message. Use the specified plan path. Check that the requested step matches that plan and that the checkout matches the requested branch. When an MR/PR is supplied, use it for the run's CI checks and verify its source branch where accessible. Flag mismatches before editing. Naming a branch or MR/PR grants no additional Git permissions.

1. Match the user's request to a real step and its approval. A clear instruction to build a settled plan can itself approve the named scope. Record that decision. Ask about unresolved choices that affect the requested work.
2. Read the table from top to bottom. A range includes both endpoints and all intervening rows. Reject an unknown, duplicated or reversed selection. Do not add missing dependencies to the user's request. Check earlier stops, dependencies across steps and prior handoffs. A pending stop still applies when the request starts after it.
3. Check the actual branch, current changes and evidence for completed work. Skip verified `done` rows. For `verifying` rows, collect outstanding results. Reconcile partial edits and resolve blockers before resuming unfinished work. If a completed change is missing from this checkout, flag the discrepancy before proceeding.
4. State the ordered IDs, first stopping point and applicable permissions. End at the earliest of the requested limit, a pending checkpoint or an unresolved blocker. Do not start a second step.

## Choose models by role

Use **Builder model** when launching builders, including for fixes, and **Reviewer model** when launching independent reviewers. Resolve each separately. For `default` or an omitted value, use the project's default for that role, then the tool's default. Keep the lead model unchanged. If a requested model is unavailable or conflicts with a project requirement, ask before substituting.

If delegation is unavailable, give the user the selected model and brief for a separate session in the required role. Wait for its report. The lead cannot serve as the builder or the independent reviewer.

## Hand off one package

Before each package, verify its prerequisites in the working source and any required commits or CI results. Pause if a prerequisite is missing. Tell the user what will change and how it will be proved. Continue without waiting when the plan is clear. Mark the row `building`. Note the starting state so you can isolate this package even when earlier work is uncommitted. Include untracked files. Without Git, keep a before snapshot of relevant files in the agreed scratch space.

Check the [size estimate](README.md#package-sizes) against the source. Record a missing size or an increase in complexity with the reason. If the work grows to L, apply the L review rules. Start one fresh builder in this checkout with the following brief.

```text
Build only [WP ID, size, assigned part if split, and outcome]. Report back to the lead when you stop editing.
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

## Splitting an oversized L package

If one builder cannot finish and prove an L package in one pass, the lead may split it into two sequential parts within the approved scope. Tell the user why and describe the two working results. Proceed without waiting when the original decisions, dependencies, checks and stopping point still hold. If either part would leave the project unusable or the split changes those terms, pause for a decision.

1. Keep the original WP ID, size and table position. Under its heading, record the boundary and done test for each part. If work has begun, wait for the builder to stop and account for existing edits first.
2. Assign one builder at a time. Review and verify the first part before starting the second with a fresh builder. Record each part's result and the next action so a later session can resume.
3. Keep the WP open until its original done test passes and a fresh reviewer has checked the combined change against the full plan. The package remains one unit for Git and checkpoints.

## Review and verify

- Wait for the builder to finish. Personally review every package against the plan, including new files and deletions. In Git, inspect status and staged and unstaged diffs relative to the starting state. Review untracked files directly. Separate this package from any earlier edits.
- Review the done test itself. Could it pass if the requested behavior were broken? Check callers, exclusions and project conventions.
- **L requires an independent review.** For **S and M**, use your discretion. Consider an extra review for subtle edge cases, shared interfaces, uncertain coverage or a difficult fix.
- Start each [fresh reviewer](agent-brief.md#fresh-reviewer) in a separate context with the reviewer model. Provide the agent brief, applicable rules, plan, review focus and actual diff including new files. Withhold the builder's report and prior conclusions. Reviewers read only, run no tests and report findings with locations.
- Resolve findings with the builder. Recheck the amended work and evidence. Run the lead's assigned checks only when editing has stopped. Follow the project's check policy for retries, budgets and wider runs.
- If blocked, preserve the work and record the exact cause, attempted checks and next action. Never silently drop a requirement or count an unavailable check as passed.

## Deliver and record

1. After local proof and review, write a dated **As built** entry under the package. Record deviations, which reviews ran, findings and resolutions. Reference the matching date and WP in [baseline.md](baseline.md), where commands and results go. Refresh [source-map.md](source-map.md) where the map changed.
2. Update the row and handoff. Mark a package `done` only when its proof, review and required checks have passed or the user has explicitly accepted a particular exception. Use `verifying` for outstanding package checks. Track broader end-of-step checks separately.
3. Follow the configured Git mode. In manual mode leave your changes unstaged. In commit modes inspect status and stage only this package's changes, including plan edits only if configured. Check the staged diff. If unrelated content would be included, pause before committing. Make one descriptive commit per package. When it includes the plan, reference the WP ID in the commit message so the record can be located without inserting its own hash.
4. Push only in configured push mode to the agreed target. Check actual CI results for the relevant revision. Send failures back to a builder and review any follow-up change without rewriting history. While checks are pending, continue only with independent work when the project permits it.
5. Record the revision where available and append later check results to the baseline. Reconcile the package state and handoff with those results. Leave any post-commit plan edits for the configured documentation workflow.

## End or pause

At a checkpoint, present the exact trial and expected results. Record the user's observations and the decision to proceed or revise. Keep new scope in separately numbered packages. At the end of the step verify the integrated outcome, outstanding checks and documentation before closing it.

Report completed IDs and revisions, what changed by file, checks and failures, review fixes, remaining risks, deferred work and the next action. Never merge or release as part of this procedure.

When work remains, give a ready-to-send resume message referencing the builder prompt with an updated `THIS RUN` block. Refresh Done and Build from the handoff, including any unfinished part. Retain the applicable plan, branch, MR/PR, builder model and reviewer model. Flag any unresolved checkpoint. Do not carry a one-run budget or permission into a new run.
