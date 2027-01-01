# AI development template

Plan a change in **steps**, split each step into numbered **work packages**, then give a lead agent a defined set to build with separate builders. Every run leaves a record that a fresh session can pick up.

## Start a project

From this directory, run the installer with the root of a new or existing project.

```sh
./setup.sh "$HOME/Projects/my-project"
```

It creates the project directory if needed and copies [docs/development](docs/development/) into it. It refuses to replace an existing plan, even an empty directory. It requires a POSIX shell and standard file utilities. The optional [scripts](docs/development/tools/README.md) need Python 3. You can also copy the folder by hand to `docs/development/` in the target project. Keep this original clean for the next project.

The installer leaves Git alone. **Commits and pushes are off by default.** During setup, choose manual changes, one local commit per package, or a commit and push per package. Choose separately how the plan files are tracked.

**Using Claude Code?** Add [agent definitions and a guard hook](claude-code/README.md) to the project's `.claude` folder.

```sh
./setup.sh --claude-code "$HOME/Projects/my-project"
```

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

Copy the planner's suggested message or fill in `THIS RUN` yourself. Keep the saved prompt reusable by editing the copy you send to the lead.

```text
Follow docs/development/builder-start-prompt.txt as lead.

THIS RUN
- Done: Step 1, WP-01.
- Build: Step 1, WP-03 only. Then stop at checkpoint A.
- Plan: docs/development/step-1.md
- Branch: step-1, already checked out
- MR/PR: !42
- Builder model: default
- Reviewer model: default
- Run limits: Local tests only
```

Replace the sample values with yours. Set `Builder model` and `Reviewer model` independently using IDs or aliases your tool accepts. For each role, `default` uses the project setting or the tool's default. Use `none` if there is no MR or PR.

For a range, write `Step 1, WP-01 through WP-03. Then stop.` For an entire step, write `Build step 1 through its next stop and look, or to completion if there is no stop.`

## After a few steps, improve the process

Start a separate session and send it this message.

```text
Follow docs/development/process-review-prompt.txt to review how step 1 was built.
```

The [process review](docs/development/process-review-prompt.txt) measures where the time went, recommends a few changes with evidence and waits for your choice.

## Recommended first run

Start with something you can try after one or two packages. Put a **stop and look** there so your feedback can change the rest of the plan. The [worked example](docs/development/example.md) shows a package inserted out of numerical order, a review finding and a pause before the final check.

- Keep IDs stable. Table order decides what gets built next.
- Keep package status and the handoff on the step page. The [index](docs/development/README.md) links steps, the [baseline](docs/development/baseline.md) records evidence and the [source map](docs/development/source-map.md) explains where to work. Questions that come up during a build wait for you in [open points](docs/development/open-points.md).
- Keep project-specific permissions, commands and CI rules in [project.md](docs/development/project.md). Only the step and scope need to change between routine build requests.
- The planner [estimates every package](docs/development/README.md#package-sizes) as S, M or L. The [lead](docs/development/lead-prompt.md) reviews every change and can request a fresh read-only review for S and M. L always gets an independent review, even when the lead splits it into two working parts. So do [sensitive changes](docs/development/project.md#people-and-agents) of any size.
- Stop refining a plan when a review round finds only wording or small details. The lead has the plan compared with the source again just before each large package.
- If the tool cannot launch agents, use separate sessions for the builder and any independent reviewer. Relay their reports to the lead.

Everything needed after installation lives in the copied folder. There is no runtime dependency on this directory.

## A Note from the human

I've used variations of this process succesfully in building projects from scratch, and continuing that development.

Do not feel limited to this pattern, its a starting point, and different projects may have different needs.

I tend to have one more more planning agent sessions creating the steps, and then separate lead development sessions.

The planning and the lead development sessions each can spawn sub-agents as appropriate to the step and package.

In my experience lead agents tend to run test suites excessively, which can slow development. I like to limit them to only running tests particular to the package being built, and let full test suite runs be done on remote git CI. As you get packages built with their tests, update your projects planning docs to arrange running tests in a balanced way.

After you build a few steps, have a separate agent session analyze the development workflow and make recommendations based on your feedback for how to improve the development process for your project.

Don't expect the starter prompts to be final, modify these as needed for your particular project.

Recursive self improvement in development process will accelerate your work.


## License

[MIT](LICENSE)
