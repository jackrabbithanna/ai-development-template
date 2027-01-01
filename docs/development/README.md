# Development plan

A **step** delivers one outcome someone can try. A **work package** (WP) is the smallest change one builder can finish and prove while leaving the project usable. A **run** authorizes a lead to build a specific part of a step, one package at a time.

## Start a session

Work from the project root. Send one of these messages, replacing the example goal and IDs with yours. You can also paste the corresponding text file into the session.

For a build or resume, copy the [builder starter's `THIS RUN` block](builder-start-prompt.txt) into your message. Fill in completed work, scope and stopping point, plan path, branch, MR/PR, builder and reviewer models, and run limits. The planner and lead prepare this block at handoff. The short messages below also work when the plan and project defaults suffice.

| When | Message |
| --- | --- |
| Once per project | Read and follow [docs/development/setup-prompt.txt](setup-prompt.txt) to set up this project. |
| When choosing what comes next | Follow [docs/development/planner-start-prompt.txt](planner-start-prompt.txt) to propose options for making imports faster. |
| To plan a step | Follow [docs/development/planner-start-prompt.txt](planner-start-prompt.txt) to plan step 1. Let people preview an import before saving it. |
| To build an approved plan | Follow [docs/development/builder-start-prompt.txt](builder-start-prompt.txt) as lead. Build step 1 from WP-01 through WP-03 in table order, then stop. |
| To resume | Follow [docs/development/builder-start-prompt.txt](builder-start-prompt.txt) as lead. Resume step 1 from the recorded handoff through WP-04, then stop. |
| After a few steps | Follow [docs/development/process-review-prompt.txt](process-review-prompt.txt) to review how step 1 was built. |

## Steps

Keep one row per step, including drafts. Link the plan as soon as it exists. Keep package status and the next action on the step page. Link from each finished package to its verification record in [baseline.md](baseline.md).

| Step | Outcome | Prerequisite steps or decisions |
| --- | --- | --- |

## How we plan

1. Start with a request or choose from [package proposals](package-proposals.md). Capture what someone will be able to do and what stays out.
2. Read the current source and tests. Walk through a real example. The planner may use [research and experimentation subagents](agent-brief.md#planning-subagents) to resolve uncertainties. Check the evidence, recommend a design, ask about choices that affect the outcome and record the user's answers separately from proposals. Plan what the change should do and why. Details such as exact line numbers, call order and measured sizes go stale as earlier packages land, so leave them to the [map made just before building](lead-prompt.md#hand-off-one-package).
3. Copy the [step template](step-template.md) to `step-N.md` here. Plan the next step in detail and keep later work in outline. See the [worked example](example.md).
4. Assign permanent IDs from WP-01 upward across the project. Check the highest ID in all real step tables, including drafts and reserved IDs. Leave gaps alone. Insert new work in **build order**, even when its number is higher than the next row.
5. [Estimate every package](#package-sizes). Check that each has a clear boundary, satisfied or earlier dependencies, a meaningful done test and a usable result. Put a **stop and look** where trying it could change the next package. End with an end-to-end check and any remaining documentation work.
6. Review the plan until a round finds only wording or small details, then stop. Two rounds are often enough, including when several agents take turns. Further questions about the source are cheaper to answer when the package is next.
7. Record the user's approval and its scope on the step. Wait for a build request to begin implementation. A request to build a settled plan can also approve the requested scope.

## Package sizes

The planner estimates the work to implement, review and prove each package. Consider how many parts must change together, what could break and how hard it would be to detect. Use the largest applicable size.

| Size | How to recognize it | Example |
| --- | --- | --- |
| S | One localized change with an established pattern and a focused test | Apply a limit to an already sorted list |
| M | Related components must agree, or several paths need integration tests | Wire the limit through a command, validation and help text |
| L | Several layers must change together, a failure is hard to reverse, or proving compatibility needs substantial work | Migrate stored tasks while preserving existing data and older clients |

Record one size per WP in the step table. Leave checkpoint sizes as `—`. For each L, explain the main risk and look for a split that leaves a usable result after each change. If the work needs to stay together, say why. If it may be too much for one builder, give the two halves and the working result of each. Revisit the estimate when scope changes.

## How we build

The [lead](lead-prompt.md) assigns one package to a separate builder, inspects the actual changes, resolves review findings, checks the result and records the handoff. The [agent brief](agent-brief.md) applies to everyone. [Project settings](project.md) own the commands, limits and Git policy. Follow the repository's instructions throughout.

- **Independent review** is required for L packages and [sensitive changes](project.md#people-and-agents) and available at the lead's discretion for other S and M packages. The lead reviews every package personally, including the [parts of a split L package](lead-prompt.md#splitting-an-oversized-l-package).
- **Package state** lives in the step table. Use `planned`, `building`, `blocked`, `verifying` and `done`. A package awaiting a required check stays `verifying`. Record the reason for any pause in the handoff.
- **Stop and look** means pause at that row, give the user the steps to try and wait for feedback. Record the answer before continuing. Moving a checkpoint needs the user's direction.
- **Questions for the user** that come up during a build go to [open-points.md](open-points.md).
- **Evidence** belongs in [baseline.md](baseline.md). Keep the [source map](source-map.md) current when ownership, entry points or constraints change. Record what was actually built under the package.
- **Completion** requires the agreed proof for every in-scope package, all required checks, resolved checkpoints and an end-to-end result. Record remaining work explicitly. Closing a step grants no release permission.

## Keep the process small

Give each rule one home and link to it from everywhere else. Keep start prompts to the scope of the run. Put scripts that are used twice in [tools](tools/README.md), since a temporary folder can be cleared. Shorten a page that agents no longer read in full.

### Process decisions

| Date | What changed and why | How we will know it worked |
| --- | --- | --- |
