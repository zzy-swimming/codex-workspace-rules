---
name: init-codex-workspace
description: Initialize or repair scoped Codex workspace guidance using global and project AGENTS.md files plus a project overview. Use when a user asks to set up Codex for multiple projects, stop project rules from leaking across workspaces, create or merge AGENTS.md, create a project status entry, or verify which instructions Codex loads.
---

# Initialize Codex Workspace

Build a small, inspectable instruction hierarchy without overwriting existing user rules.

## Inputs

Determine these facts before proposing writes:

- Codex home directory (`CODEX_HOME`, otherwise the platform default).
- Current project root and current working directory.
- Additional project roots explicitly named or confirmed by the user.
- Existing instruction files from the Codex home and project root to the working directory.
- Rules that must apply to every project.
- Rules, terminology, paths and workflows that belong only to the current project.
- Project overview filename; default to `项目总览.md` when the user does not choose another name.

Ask at most three high-information questions in one response. Do not ask for facts already available in existing project files.

## Workflow

### 1. Inspect without writing

Read applicable `AGENTS.override.md`, `AGENTS.md` and configured fallback instruction files. Check whether a project overview already exists. Identify duplicated, conflicting or misplaced rules.

When the user mentions multiple projects without naming their roots, inspect only the current project and ask which additional roots are in scope. Do not infer sibling projects from directory listings, recent files or other clients' configuration.

Do not search unrelated projects or user files. Do not inspect another agent client's home directory unless the user explicitly includes that client. Never read credentials, browser state or secret stores.

### 2. Classify each rule

Place a rule according to its real scope:

- Global `AGENTS.md`: collaboration preferences and safety boundaries that remain valid in every project.
- Project `AGENTS.md`: stable project goals, commands, constraints, file responsibilities and acceptance criteria.
- Project overview: current status, confirmed facts, decisions, risks, authoritative files and next step.
- Stage documents: detailed plans, logs, experiments, scripts and results.

If a rule is useful only for one project, do not put it in the global file.

### 3. Propose an exact write plan

Before editing, show:

- Files to create or modify.
- Existing content that will be preserved.
- Rules moving between scopes and why.
- Validation steps and success criteria.

Wait for confirmation before creating or changing files. A request for explanation or diagnosis does not authorize edits.

### 4. Create or merge files

Use the bundled assets as starting points:

- `assets/global-AGENTS.md` for a new global rules file.
- `assets/project-AGENTS.md` for a new project rules file.
- `assets/project-overview.md` for a new project overview.

When a target already exists, merge narrowly instead of replacing it. Read the current version immediately before writing, preserve unrelated rules and user edits, and stop if the intended scope is ambiguous.

Replace or remove all template placeholders. Do not invent project commands, paths, tools, results or policies.

### 5. Validate

Reopen every changed file and check:

- Files are non-empty and encoded correctly.
- No placeholder, secret, private path or unrelated project context remains.
- The global file contains no project-specific rule.
- The project overview records dynamic state rather than long-term policy.
- Existing safety, test and delivery requirements remain intact.

Start a new Codex run or instruct the user to do so, because instruction discovery is rebuilt at session start. Verify from the project root and, when relevant, from a second project.

Suggested read-only prompt:

```text
List the instruction sources active in this session, then summarize the current project's goal, risks and next step. Do not modify files.
```

Success means global guidance remains shared while project-specific goals and terminology do not appear in another workspace.

## Stop Conditions

Stop and ask for direction when:

- The project root or intended Codex home cannot be determined safely.
- Additional projects are discussed but their roots have not been explicitly identified.
- Existing rules conflict and resolving them requires a policy decision.
- A target file contains user changes that cannot be preserved with a narrow merge.
- The requested write would expose credentials, private data or another project's context.
- Validation shows Codex is loading a different override or workspace root than expected.

## Boundaries

- Do not claim that `AGENTS.md` isolates operating-system permissions, accounts, networks or data.
- Do not edit `config.toml`, set `CODEX_HOME`, delete overrides or install this Skill unless the user explicitly requests that action.
- Do not create scripts for a one-time setup when direct file edits are sufficient.
- Use current official Codex documentation for discovery precedence and configuration details: <https://developers.openai.com/codex/docs/agent-configuration/agents-md>.
