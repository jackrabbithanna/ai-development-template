# AI development template

Plan a change in **steps**, split each step into numbered **work packages**, then give a lead agent a defined set to build with separate builders. Every run leaves a record that a fresh session can pick up.

## Start a project

From this directory, run the installer with the root of a new or existing project.

```sh
./setup.sh "$HOME/Projects/my-project"
```

It creates the project directory if needed and copies [docs/development](docs/development/) into it. It refuses to replace an existing plan, even an empty directory. It requires a POSIX shell and standard file utilities. You can also copy the folder by hand to `docs/development/` in the target project. Keep this original clean for the next project.

The installer leaves Git alone. **Commits and pushes are off by default.** During setup, choose manual changes, one local commit per package, or a commit and push per package. Choose separately how the plan files are tracked.

## Three messages to get started

Start your agent in the **target project root**. Send each message at the appropriate point. Replace the sample goal, step and IDs with your own. You can paste the linked prompts directly if your agent cannot load a prompt by path.

**1. [Set up the project](docs/development/setup-prompt.txt) once.**

```text
Read and follow docs/development/setup-prompt.txt to set up this project.
```

The agent inspects the repository, asks about unresolved choices, records the actual test commands and captures a baseline. For a new project, tell it what you intend to build.

**2. [Plan a step](docs/development/planner-start-prompt.txt) and review the proposal.**

```text
Follow docs/development/planner-start-prompt.txt to plan step 1. Let me
limit how many open tasks the command prints. Keep existing scripts working.
```

The planner recommends a design, asks questions and writes `docs/development/step-1.md`. It ends with a suggested build message for your review. If you have several competing ideas, ask the planner to propose options first.

**3. [Build the selected packages](docs/development/builder-start-prompt.txt) in a fresh session.**

```text
Follow docs/development/builder-start-prompt.txt as lead. Build step 1
from WP-01 through WP-03 in table order, then stop.
```

Use the actual package IDs from your plan. To run an entire step, say **Build step 1 through its next stop and look, or to completion if there is no stop.** To pick up paused work, give your feedback and ask the lead to resume from the handoff through a named package.

## Recommended first run

Start with something you can try after one or two packages. Put a **stop and look** there so your feedback can change the rest of the plan. The [worked example](docs/development/example.md) shows a package inserted out of numerical order, a review finding and a pause before the final check.

- Keep IDs stable. Table order decides what gets built next.
- Keep package status and the handoff on the step page. The [index](docs/development/README.md) links steps, the [baseline](docs/development/baseline.md) records evidence and the [source map](docs/development/source-map.md) explains where to work.
- Keep project-specific permissions, commands and CI rules in [project.md](docs/development/project.md). Only the step and scope need to change between routine build requests.
- Use a separate builder for each package. The [lead](docs/development/lead-prompt.md) reviews the actual changes. If the tool cannot launch agents, use a second session for the builder and relay its report. Large packages also get a fresh read-only review.

Everything needed after installation lives in the copied folder. There is no runtime dependency on this directory.
