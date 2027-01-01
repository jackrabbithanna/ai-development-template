# Leading a build

Use this procedure for each run started with the [builder prompt](builder-start-prompt.txt). Keep the [project rules](project.md) and [agent brief](agent-brief.md) in force. The lead stays responsible through the handoff. Nothing here depends on which model the lead runs on.

**These pages are the process.** If an older brief, a saved memory or a start prompt describes the procedure differently, follow these pages and tell the user. The start prompt decides the scope of the run.

## Establish this run

Read only what the next package needs. A lead that reads everything first may lose it to a context summary before the first builder starts.

1. The step page's [handoff](step-template.md#handoff), decisions, step rules and package table, then the section for the package that is next. Read later sections when their turn comes.
2. [project.md](project.md) and [agent-brief.md](agent-brief.md) in full.
3. [Open points](open-points.md) that affect this step.
4. Search [source-map.md](source-map.md) and [baseline.md](baseline.md) for the entries you need once they are long.

Use the `THIS RUN` block in the user's message. Check that the requested step matches the plan and that the checkout matches the requested branch. When an MR/PR is supplied, use it for the run's CI checks and verify its source branch where accessible. Flag mismatches before editing. Naming a branch or MR/PR grants no additional Git permissions.

1. Match the user's request to a real step and its approval. A clear instruction to build a settled plan can itself approve the named scope. Record that decision. Ask about unresolved choices that affect the requested work.
2. Read the table from top to bottom. A range includes both endpoints and all intervening rows. Reject an unknown, duplicated or reversed selection. Do not add missing dependencies to the user's request. Check earlier stops, dependencies across steps and prior handoffs. A pending stop still applies when the request starts after it.
3. Check the actual branch, current changes and evidence for completed work. Skip verified `done` rows. For `verifying` rows, collect outstanding results. Reconcile partial edits and resolve blockers before resuming unfinished work. If a completed change is missing from this checkout, flag the discrepancy before proceeding.
4. State the ordered IDs, first stopping point and applicable permissions. End at the earliest of the requested limit, a pending checkpoint or an unresolved blocker. Do not start a second step.

## Choose models by role

Use **Builder model** when launching builders, including for fixes, and **Reviewer model** when launching independent reviewers. Resolve each separately. For `default` or an omitted value, use the project's default for that role, then the tool's default. Keep the lead model unchanged. If a requested model is unavailable or conflicts with a project requirement, ask before substituting.

If delegation is unavailable, give the user the selected model and brief for a separate session in the required role. Wait for its report. The lead cannot serve as the builder or the independent reviewer.

## Hand off one package

Before each package, verify its prerequisites in the working source and any required commits or CI results. Pause if a prerequisite is missing. Tell the user what will change and how it will be proved. Continue without waiting when the plan is clear. Mark the row `building`. Note the starting state so you can isolate this package even when earlier work is uncommitted. Include untracked files. Without Git, keep a before snapshot of relevant files in the agreed scratch space.

Check the [size estimate](README.md#package-sizes) against the source. Record a missing size or an increase in complexity with the reason. If the work grows to L, apply the L review rules.

**For an L package, compare the plan with the source first.** Start a [mapping subagent](agent-brief.md#planning-subagents) while the builder of an earlier package works. Correct factual details in the plan with a dated note. Bring the points that are the user's to decide to them before the builder starts.

Write the brief to a file in the scratch space and start one fresh builder in this checkout. Its message needs only the path of the brief and anything particular to this launch. Aim for a brief of at most two or three pages.

```text
Build only [WP ID, size, assigned part if split, and outcome]. Report back to the lead when you stop editing.
Rules — docs/development/agent-brief.md and project.md, plus [repository and step constraints]
Plan — [step path, line ranges or headings, decisions, what you settled where the plan is silent]
Starting point — [prerequisites, existing edits to preserve, files and functions by name]
Build — [behavior, reuse, expected files, exclusions, done test]
Checks
  Cases to prove — [success, failure and regression scenarios]
  Applicable triggers — [names from project.md and why]
  Wider checks left to others — [specific checks and owners]
```

Write for a session that knows nothing of this one. Point to rules by path so that they stay in one place. Copy in the findings of a map that apply. If the builder cannot read the files, paste them instead.

Start each subagent's description with its role and package, such as `Build WP-07 import preview`, `Review WP-07`, `Fix WP-07` or `Map WP-09`. [Measurement](#measure-the-run) depends on it. While a builder works, prepare the next brief or update the records. Stay **one brief ahead and no more.** The work in between changes what a later brief relies on, and every brief takes up your context. Start nothing that edits the source or runs tests.

If the builder reports a mismatch, inspect it. Correct a factual detail with a dated note and rebrief. Bring changes to behavior, risk or scope to the user before proceeding.

## Splitting an oversized L package

Use the split the plan gives. If one builder still cannot finish and prove the work in one pass, the lead may split an L package into two sequential parts within the approved scope. **Tell the user why before the first part starts** and describe the two working results. Every extra part costs a brief, a build, a review and a round of checks. Proceed without waiting when the original decisions, dependencies, checks and stopping point still hold. If either part would leave the project unusable or the split changes those terms, pause for a decision.

1. Keep the original WP ID, size and table position. Under its heading, record the boundary and done test for each part. If work has begun, wait for the builder to stop and account for existing edits first.
2. Assign one builder at a time. Review and verify the first part before starting the second with a fresh builder. Record each part's result and the next action so a later session can resume.
3. Keep the WP open until its original done test passes and a fresh reviewer has checked the combined change against the full plan. The package remains one unit for Git and checkpoints.

## Review and verify

- Wait for the builder to finish. Personally review every package against the plan, including new files and deletions. In Git, inspect status and staged and unstaged diffs relative to the starting state. Review untracked files directly. Separate this package from any earlier edits.
- Review the done test itself. Could it pass if the requested behavior were broken? Check callers, exclusions and project conventions.
- **L requires an independent review.** For **S and M**, use your discretion. Consider an extra review for subtle edge cases, shared interfaces, uncertain coverage or a difficult fix. Follow the project's rule for [sensitive changes](project.md#people-and-agents).
- Start each [fresh reviewer](agent-brief.md#fresh-reviewer) in a separate context with the reviewer model. Provide the agent brief, applicable rules, plan, review focus and actual diff including new files. Withhold the builder's report **and your own findings**. Its fresh view may be all it adds. Reviewers read only, run no tests and report findings with locations.
- **Send the fixes to the same builder in one message** when both reviews are in, most serious first. If that builder is gone, write the fixes as a brief of their own for a fresh one. Say what is in the tree, where each fault is, how it fails, which test should prove the fix and what to leave alone.
- Recheck the amended work and evidence. Run the lead's assigned checks once, when editing has stopped. Do not repeat the builder's tests on unchanged code. Follow the project's check policy for retries, budgets and wider runs.
- If blocked, preserve the work and record the exact cause, attempted checks and next action. Never silently drop a requirement or count an unavailable check as passed.

Plain `git diff` leaves new files out. This writes a full diff for a reviewer without touching what the user has staged. Run it from the repository root and replace `SCRATCH`.

```sh
cp "$(git rev-parse --git-path index)" SCRATCH/index
GIT_INDEX_FILE=SCRATCH/index git add -N .
GIT_INDEX_FILE=SCRATCH/index git diff HEAD > SCRATCH/wp-07.patch
```

## Deliver and record

1. After local proof and review, write a dated **As built** entry under the package in at most about 25 lines. Record deviations, what was settled, which reviews ran, findings and resolutions. Reference the matching date and WP in [baseline.md](baseline.md), where commands and results go. Refresh [source-map.md](source-map.md) where the map changed.
2. Update the row and handoff. Mark a package `done` only when its proof, review and required checks have passed or the user has explicitly accepted a particular exception. Use `verifying` for outstanding package checks. Track broader end-of-step checks separately.
3. Add anything the user should decide to [open-points.md](open-points.md), with what you did meanwhile. A question that exists only in a message gets lost.
4. Follow the configured Git mode. In manual mode leave your changes unstaged. In commit modes inspect status and stage only this package's changes, including plan edits only if configured. Check the staged diff. If unrelated content would be included, pause before committing. Make one commit per package. Start its first line with the WP ID and keep it to about 72 characters. Explain what it does and what it decides in a short body. The full record belongs on the step page.
5. Push only in configured push mode to the agreed target. **Watch CI in the background after each push,** so that you are told when it ends. With GitHub that is `gh run watch RUN_ID --exit-status` as a background command. If the tool has no background commands, check before each new package. Check actual CI results for the relevant revision. Read a failure at once and decide whether the code or the test is wrong, but edit only when no builder is at work. Send failures back to a builder by the name of the failing test and review any follow-up change without rewriting history. While checks are pending, continue only with independent work when the project permits it.
6. Record the revision where available and append later check results to the baseline. Reconcile the package state and handoff with those results. Leave any post-commit plan edits for the configured documentation workflow.

## Measure the run

Add a row to [package times](baseline.md#package-times) for each package. Record minutes for building, review, fixes and your own checks, and whether CI passed the first time. In Claude Code `python3 docs/development/tools/session_report.py --part WP-07` reads most of this from the session log. Elsewhere note the start and end of each stage. The [process review](process-review-prompt.txt) uses these figures.

## Save your place

Do this at the end of a run, when the user asks, or after your own context has been summarized twice. Wait until no builder is at work. Rewrite the [handoff](step-template.md#handoff) on the step page so that a session that knows nothing of this one can continue.

- Verify every claim against the tree and every path by listing it. Name scratch files that are still needed. Move anything that should last, such as a test harness, into the project.
- Say what was not checked and what you believe but did not confirm.
- Put decisions on the page they concern. If a saved memory repeats a rule from these pages, reduce it to a link.

A new session cannot write to this session's subagents. It starts a fresh builder for any remaining fixes.

## End or pause

At a checkpoint, present the exact trial and expected results. Record the user's observations and the decision to proceed or revise. Keep new scope in separately numbered packages. At the end of the step verify the integrated outcome, outstanding checks and documentation before closing it.

Report completed IDs and revisions, what changed by file, checks and failures, review fixes, remaining risks, new open points, deferred work and the next action. Never merge or release as part of this procedure.

When work remains, give a ready-to-send resume message referencing the builder prompt with an updated `THIS RUN` block. Refresh Done and Build from the handoff, including any unfinished part. Retain the applicable plan, branch, MR/PR, builder model and reviewer model. Flag any unresolved checkpoint. Do not carry a one-run budget or permission into a new run.
