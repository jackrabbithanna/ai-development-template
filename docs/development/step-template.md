# Step N — Outcome in a few words

_Copy to `step-N.md`. Replace sample IDs in the table, links, headings and dependencies with the next available project IDs. Repeat the package section as needed and remove unused guidance. Register the step in the [development plan](README.md)._

**Plan** — Draft. Record approval date, who decided, scope and any later revisions.  
**Prerequisites** — Earlier steps, external decisions, environments or constraints.  
**Working context** — Branch or snapshot, PR if relevant and any tighter run limits.

## What the user asked for

Describe who needs this, what they do today, the result they want and one observable end-to-end success case. Name the exclusions.

## What the source has today

Trace a real example through entry points, data and tests. Link the files, relevant design sections and experiments. Separate observations from assumptions. For a new project, name what needs to exist first.

## Research and experiments

_Optional. For each question worth recording, summarize the evidence, cite sources or give reproducible trial steps, state any limits and explain how the finding affected the plan._

## Decisions and open questions

| Date | Question | Decision or recommendation and reason | Who decided or what is still open |
| --- | --- | --- | --- |

## How it works

Walk through the expected behavior and a failure path. Explain the implementation, what to reuse, the constraints that must hold throughout, and any compatibility or migration risks. Add a sketch if useful.

## Packages in build order

_Use the [size criteria](README.md#package-sizes) to estimate every WP as S, M or L. Give checkpoints a dash._

| ID | Working result | Needs | Size | State |
| --- | --- | --- | --- | --- |
| [WP-01](#wp-01) | First independently verifiable change | None | S | planned |
| [Stop and look A](#stop-and-look-a) | Decision to make before continuing | WP-01 | — | pending |
| [WP-02](#wp-02) | Integrated result and final checks | WP-01, A | M | planned |

**Why this order** — Explain dependencies and any independent work.

**Rules for all packages** — Step-specific constraints and links to applicable decisions. Use the [project check policy](project.md#how-checks-run).

### WP-01

**Build** — Describe the change and its observable result.  
**Read** — Exact decision, specification and source sections.  
**Touch and reuse** — Likely code, tests, user docs, existing helpers and interfaces.  
**Leave out** — Boundaries and later work.  
**Prove** — Cases to write, named check triggers and broader coverage left to others.  
**Done when** — A runnable command or reproducible action with its expected result.

**Review focus** — For L, explain the risk, why the work stays together and what the independent reviewer should check. For S or M, note any reason to request an extra review.

**As built** — Record the date, revision or snapshot, meaningful differences, any split and results by part, reviews performed, findings and fixes, and a reference to the verification record.

### WP-02

_Repeat the package fields. Include the integrated check, documentation sweep and any required final coverage._

## Stop and look A

1. Give the user a safe starting state and an action to try.
2. State what should happen, what to report and which decision it affects.

**Feedback and decision** — Record the date and the user's own observations. Update the checkpoint row when resolved.

## What must hold

| Requirement or risk | Package that addresses it | Proof or manual trial |
| --- | --- | --- |

## Left out

List deferred work, known risks and any candidates for [later steps](package-proposals.md).

## Handoff

Keep this current. Record the last run's date and scope, relevant local changes, outstanding CI or user checks, blockers, and the exact next action. At closure record the integrated result and any remaining limitations.
