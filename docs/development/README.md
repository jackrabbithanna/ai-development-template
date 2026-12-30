# Development plan

A **step** delivers one outcome someone can try. A **work package** (WP) is the smallest change one builder can finish and prove while leaving the project usable. A **run** authorizes a lead to build a specific part of a step, one package at a time.

## Start a session

Work from the project root. Send one of these messages, replacing the example goal and IDs with yours. You can also paste the corresponding text file into the session.

| When | Message |
| --- | --- |
| Once per project | Read and follow [docs/development/setup-prompt.txt](setup-prompt.txt) to set up this project. |
| When choosing what comes next | Follow [docs/development/planner-start-prompt.txt](planner-start-prompt.txt) to propose options for making imports faster. |
| To plan a step | Follow [docs/development/planner-start-prompt.txt](planner-start-prompt.txt) to plan step 1. Let people preview an import before saving it. |
| To build an approved plan | Follow [docs/development/builder-start-prompt.txt](builder-start-prompt.txt) as lead. Build step 1 from WP-01 through WP-03 in table order, then stop. |
| To resume | Follow [docs/development/builder-start-prompt.txt](builder-start-prompt.txt) as lead. Resume step 1 from the recorded handoff through WP-04, then stop. |

## Steps

Keep one row per step, including drafts. Link the plan as soon as it exists. Keep package status and the next action on the step page. Link from each finished package to its verification record in [baseline.md](baseline.md).

| Step | Outcome | Prerequisite steps or decisions |
| --- | --- | --- |

## How we plan

1. Start with a request or choose from [package proposals](package-proposals.md). Capture what someone will be able to do and what stays out.
2. Read the current source and tests. Walk through a real example. Recommend a design, ask about choices that affect the outcome and record the answers separately from proposals.
3. Copy the [step template](step-template.md) to `step-N.md` here. Plan the next step in detail and keep later work in outline. See the [worked example](example.md).
4. Assign permanent IDs from WP-01 upward across the project. Check the highest ID in all real step tables, including drafts and reserved IDs. Leave gaps alone. Insert new work in **build order**, even when its number is higher than the next row.
5. Check that each package has a clear boundary, satisfied or earlier dependencies, a meaningful done test and a usable result. Put a **stop and look** where trying it could change the next package. End with an end-to-end check and any remaining documentation work.
6. Record the user's approval and its scope on the step. Wait for a build request to begin implementation. A request to build a settled plan can also approve the requested scope.

## How we build

The [lead](lead-prompt.md) assigns one package to a separate builder, inspects the actual changes, resolves review findings, checks the result and records the handoff. The [agent brief](agent-brief.md) applies to everyone. [Project settings](project.md) own the commands, limits and Git policy. Follow the repository's instructions throughout.

- **Package state** lives in the step table. Use `planned`, `building`, `blocked`, `verifying` and `done`. A package awaiting a required check stays `verifying`. Record the reason for any pause in the handoff.
- **Stop and look** means pause at that row, give the user the steps to try and wait for feedback. Record the answer before continuing. Moving a checkpoint needs the user's direction.
- **Evidence** belongs in [baseline.md](baseline.md). Keep the [source map](source-map.md) current when ownership, entry points or constraints change. Record what was actually built under the package.
- **Completion** requires the agreed proof for every in-scope package, all required checks, resolved checkpoints and an end-to-end result. Record remaining work explicitly. Closing a step grants no release permission.
