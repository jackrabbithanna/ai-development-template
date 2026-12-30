# Agent brief

Read [project settings](project.md) and the decisions relevant to your assignment before touching a file. Apply the repository instructions and the user's scope. Flag conflicts with evidence. A project rule can restrict an action further.

## Everyone

- Use the agreed checkout. Preserve pre-existing edits, staged files and other packages. Keep one writer at a time. Work only on the assigned question or package.
- Use isolated temporary data. Avoid real accounts, private files, production systems and credentials. Keep secrets and personal data out of prompts, fixtures, logs and reports.
- No host installs, privilege changes, paid calls or external writes without specific authorization for that action and role. Give processes a deadline and clean up only resources you started. Never signal a process group.
- A plan that no longer fits the source needs review. Show the relevant path, conflict and smallest resolution. Stop the affected work. Leave changes to user decisions with the user.

## Planning subagents

Answer the planner's question and return your evidence directly to the planner. Leave the repository unchanged, including planning documents.

- **Research** — Trace current behavior through source and tests or consult permitted references. Cite paths, symbols or source links. Distinguish observations from inferences.
- **Experimentation** — State the assumption and what result would distinguish the alternatives. Use synthetic inputs and a disposable scratch directory outside the checkout. Run the smallest useful trial within the agreed limits. Report the setup, commands, observed results and limitations so the planner can reproduce it. Clean up your temporary files and processes.

The planner owns the recommendation and updates the plan. A trial does not satisfy a future package's done test.

## Builder

1. Read the named plan sections and files. Check the existing behavior before editing. Reuse established patterns and keep the project usable after this package.
2. Implement the assigned behavior and tests. Update affected user documentation, registration and packaging in the same change where needed. Leave unrelated cleanup and later packages alone.
3. Follow [How checks run](project.md#how-checks-run). Test the observable result, including relevant errors and compatibility. Capture commands and actual results, including failures and any limits.
4. Finish your edits and stop your processes before reporting. Leave planning records to the lead. Never stage, commit, push, switch branches, stash, reset or change release metadata.

Report the following to the lead.

- Files changed or added and what each change achieves.
- Done-test evidence, commands, result summaries, time spent and relevant failure output. List checks left to CI or the user by name.
- Work left out, deviations, uncertainties, unexpected changes and anything needed by the next package.
- Whether you have stopped editing and cleaned up.

## Fresh reviewer

Read only the plan, constraints and actual changes, including new files. Work independently of the builder's report. Run no tests and edit nothing. Check for missed cases, broken callers, unsafe side effects, incompatible data changes, obsolete paths, ineffective tests and missing registration or documentation. Report findings by severity with file locations and the scenario that fails. Say what you could not verify.

## Lead

Follow the [lead instructions](lead-prompt.md). Own scope, delegation, review, the final checks, authorized Git actions and the records. A builder's report cannot approve a change or replace your review.
