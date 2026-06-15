# Using This Prompt Library With Codex

This folder is a snapshot of `marcbln/ai-coding-prompts`, kept separately from
the older `agent-prompts` collection so both libraries remain usable.

## Best Ways To Use It

Use these prompts as reference workflows, not as permanent always-on
instructions. Pick the smallest prompt that matches the task, paste or mention
that file to Codex, and add your real project constraints.

Good examples:

```text
Use agent-prompts/marcbln-ai-coding-prompts/global-workflows/tdd-feature.md
as the workflow for this feature. First inspect the repo, then make a plan, then
implement and run the relevant tests.
```

```text
Use agent-prompts/marcbln-ai-coding-prompts/global-skills/code-review/SKILL.md
as review guidance. Review this branch for bugs, regressions, and missing tests.
```

```text
Use the BDD flow in agent-prompts/marcbln-ai-coding-prompts/global-workflows:
start with bdd1_architect_agent.md, then pause before implementation.
```

## Folder Map

- `global-workflows/`: task-level workflows such as architecture, TDD, reviews,
  changelogs, PRDs, and implementation plans.
- `global-skills/`: Codex-style skill folders. These are the best candidates to
  promote into real Codex skills later.
- `conventions/`: language and framework conventions you can attach to a task.
- `iamhenry/`: a large collection of reusable prompts, modes, and project starter
  material.
- `adapters/`: integration notes for tools like Ruler.
- `cli/`: source for the prompt management CLI from the original repo.
- `TRASH/`: archived or experimental material. Treat this as reference only.

## Codex Usage Rules

For best results, give Codex three things:

1. The prompt file or workflow to follow.
2. The concrete target, such as the repo, feature, bug, branch, or files.
3. The stop condition, such as "open a PR-ready diff", "only produce a plan", or
   "run tests and report failures".

Avoid loading the entire library into one task. These prompts are numerous and
some overlap. Better results come from selecting one workflow plus any one or two
supporting convention files.

## When To Convert To A Real Codex Skill

Convert a prompt into a Codex skill when you expect to reuse it often. A good
skill has a `SKILL.md` with a clear trigger, a reliable workflow, and optional
scripts or references. The folders under `global-skills/` are already closest to
that structure.

For one-off work, just reference the prompt file in chat. For repeated work
across repos, install or copy the relevant skill folder into your Codex skills
directory and keep it focused.

## Recommended Starting Points

- Feature planning: `global-workflows/create-masterplan.md`
- Implementation from a plan: `global-workflows/implement-plan.md`
- TDD feature work: `global-workflows/tdd-feature.md`
- Bugfix workflow: `global-workflows/tdd-bugfix.md`
- Code review: `global-workflows/review-code-language-agnostic.md`
- PR review: `global-workflows/pr-review.md`
- Architecture pass: `global-workflows/architect.md`
- Repo conventions: files under `conventions/`

## Prompt Pattern

```text
Use <path-to-prompt> as guidance for this task.

Task:
<what you want done>

Context:
<repo, files, constraints, stack, business rules>

Boundaries:
<what not to change, whether to ask before broad edits, test expectations>

Done when:
<clear completion criteria>
```

