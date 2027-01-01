# Agent brief

The common rules for every agent that plans, builds or reviews here. A package brief links to this page and does not repeat it. Read [project settings](project.md) with it.

If instructions disagree, the user's safety rules come first, then the repository's instructions, the project settings, this page and the package brief. A project rule can restrict an action further. Flag a conflict with evidence.

## What to read

Read in this order, and no more than the assignment needs.

1. This page and [project.md](project.md).
2. Your brief, or the question you were given.
3. The parts of the step page the brief names. Do not read a long step page from end to end.
4. The entries in [source-map.md](source-map.md) for the files you will change. Search for them by name.
5. The source itself. In a large file list the definitions first, then read the functions you need.

**Start writing early.** Read what the first piece needs, write it, then read on for the next. In one measured run builders read 140,000 to 520,000 tokens before their first edit. Four of eleven had their context summarized before they had written anything and read much of it again.

**Keep notes** in your scratch folder on what you settled and where things are. If your context is summarized, continue from the notes.

## Everyone

- Use the agreed checkout. Preserve pre-existing edits, staged files and other packages. Keep one writer at a time. Work only on the assigned question or package.
- Use isolated temporary data. Avoid real accounts, private files, production systems and credentials. Keep secrets and personal data out of prompts, fixtures, logs and reports.
- No host installs, privilege changes, paid calls or external writes without specific authorization for that action and role. Give processes a deadline and clean up only resources you started. Never signal a process group.
- Keep trial files and memory use small, and put a limit on any loop that writes or grows something. Keep your notes until the package is delivered. A later agent may need them.
- A plan that no longer fits the source needs review. Show the relevant path, conflict and smallest resolution. Stop the affected work. Leave changes to user decisions with the user.

## Planning subagents

Answer the question and return your evidence directly to whoever asked. Leave the repository unchanged, including planning documents.

- **Research** — Trace current behavior through source and tests or consult permitted references. Cite paths, symbols or source links. Distinguish observations from inferences.
- **Experimentation** — State the assumption and what result would distinguish the alternatives. Use synthetic inputs and a disposable scratch directory outside the checkout. Run the smallest useful trial within the agreed limits. Report the setup, commands, observed results and limitations so the planner can reproduce it. Clean up your temporary files and processes.
- **Mapping** — Compare one package's plan with the current source just before it is built. List first each point where they disagree or the plan is silent, with a recommendation, and mark those that are the user's to decide. Then list the files and functions involved, their callers, registries kept by hand and existing tests the work will affect. Write the map to the scratch location you were given.

The planner or lead owns the recommendation and updates the plan. A trial does not satisfy a future package's done test.

## Builder

1. Check the existing behavior before editing. Reuse established patterns and keep the project usable after this package.
2. Implement the assigned behavior and tests. Update affected user documentation, registration and packaging in the same change where needed. Leave unrelated cleanup and later packages alone.
3. Follow [How checks run](project.md#how-checks-run). Test the observable result, including relevant errors and compatibility. If you edited an existing test file, run that whole file once after your last edit, because its other tests probably rely on the same behavior. Leave slow files to the wider run and say so. Read the number of tests that ran. **A run that selected no tests proves nothing,** even if it exits successfully.
4. Finish your edits and stop your processes before reporting. Leave planning records to the lead. Never stage, commit, push, switch branches, stash, reset or change release metadata.

Report the following to the lead.

- Files changed or added and what each change achieves.
- Done-test evidence, commands, result summaries, time spent and relevant failure output. List checks left to CI or the user by name.
- Work left out, deviations, uncertainties, unexpected changes and anything needed by the next package.
- Any edit made after the last check that covers it.
- Whether you have stopped editing and cleaned up.

**For a round of fixes,** change what is listed and no more. Report each fix with the test that proves it. If a fix cannot be made as written, stop and say so.

## Fresh reviewer

Read only the plan, constraints and actual changes, including new files. Work independently of the builder's report and the lead's own findings. Run no tests and edit nothing. Check for missed cases, broken callers, unsafe side effects, incompatible data changes, obsolete paths, ineffective tests and missing registration or documentation.

For each finding give the location, what is wrong, the input or order of events that makes it fail, how sure you are and the smallest fix. Put the most serious first and leave out matters of taste. Say what you could not verify.

## Lead

Follow the [lead instructions](lead-prompt.md). Own scope, delegation, review, the final checks, authorized Git actions and the records. A builder's report cannot approve a change or replace your review.
