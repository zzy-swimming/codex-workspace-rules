---
name: init-codex-workspace
description: Initialize, repair, or safely distill a Codex workspace into scoped global and project AGENTS.md files plus a project overview. Use when a user wants durable project continuity across new conversations, models, collaborators, or multiple projects; wants to merge or sanitize existing instructions; or needs optional teaching, research, handoff, or bounded-autonomy rules without overwriting current guidance.
---

# Initialize Codex Workspace

Build a small, inspectable project-memory system. Keep the default setup concise, then add only the optional capability modules the user actually needs.

## Inputs

Determine these facts before proposing writes:

- Codex home directory (`CODEX_HOME`, otherwise the platform default).
- Current project root and current working directory.
- Additional project roots explicitly named or confirmed by the user.
- Applicable global and project instruction files.
- Existing project overview or equivalent status entry.
- Whether the user wants the core setup only or any optional capability modules.
- Whether the output is private, team-shared, or intended for public release.

Do not ask for facts already available in applicable files. Ask at most three high-information questions in one response.

## Capability Modules

Always use the core templates. Read and merge an optional module only when the user selects it or existing rules clearly require preserving the same behavior:

| Module | Asset | Default scope | Use for |
| --- | --- | --- | --- |
| Teaching | `assets/modules/teaching.md` | Global | Explanations, learning, reproducible user operation |
| Research | `assets/modules/research.md` | Project | Evidence retrieval, citation boundaries, staged research |
| Handoff | `assets/modules/handoff.md` | Project | New conversations, model changes, collaborators, device moves |
| Bounded autonomy | `assets/modules/bounded-autonomy.md` | Project | Long tasks with explicit authorization and stop conditions |

Do not install every module by default. A module belongs globally only when the behavior should apply to every project.

## Workflow

### 1. Inspect without writing

Read applicable `AGENTS.override.md`, `AGENTS.md`, configured fallback instruction files, and the current project overview. Identify:

- duplicated, conflicting, misplaced, stale, or overly specific rules;
- project facts that exist only in conversation history;
- personal paths, credentials, account details, or unrelated project context;
- combined instruction size and likely pressure against `project_doc_max_bytes`;
- the current target, status, risks, authoritative inputs, and next step.

When multiple projects are mentioned without explicit roots, inspect only the current project and ask which additional roots are in scope. Do not infer sibling projects from directory listings or other clients' configuration.

### 2. Classify content by responsibility

- Global `AGENTS.md`: collaboration preferences and safety boundaries valid across projects.
- Project `AGENTS.md`: stable project goals, commands, constraints, file responsibilities, and acceptance criteria.
- Project overview: current status, confirmed facts, decisions, risks, authoritative files, and next step.
- Stage documents: detailed plans, logs, experiments, scripts, and results.
- Skill: a repeatable workflow with clear triggers, steps, validation, and stop conditions.

Do not turn every preference into a rule. Keep only behavior that is stable, useful, and testable.

### 3. Propose an exact write plan

Before editing, show:

- files to create or modify;
- existing content that will be preserved;
- selected optional modules and their scope;
- rules moving between scopes and why;
- content that will be removed or generalized for privacy;
- validation steps and success criteria.

Wait for explicit confirmation. A request for explanation, diagnosis, or examples does not authorize writes.

### 4. Create or merge narrowly

Use these bundled assets as starting points:

- `assets/global-AGENTS.md`
- `assets/project-AGENTS.md`
- `assets/project-overview.md`

Read only the selected module assets. When a target exists, merge narrowly instead of replacing it. Read the current version immediately before writing, preserve unrelated user rules, and stop if resolving a conflict requires a policy decision.

Replace template placeholders only with confirmed facts. Do not invent commands, paths, tools, results, policies, or project state.

### 5. Audit privacy and instruction size

For public or team-shared output, run:

```text
python scripts/audit_public_workspace.py <target> --deny-term "<private project name>"
```

The audit detects likely credentials, private keys, emails, personal absolute paths, denied terms, unresolved placeholders, and oversized instruction files. Treat findings as a review queue; never auto-redact because automatic replacement can destroy meaning.

### 6. Reopen and validate

Check every changed file:

- non-empty and correctly encoded;
- no unresolved placeholder unless it is intentionally part of a reusable template;
- no secret, personal path, account detail, or unrelated project context;
- global rules contain no project-specific state;
- project rules contain stable guidance rather than daily progress;
- the overview identifies target, current status, risks, authoritative inputs, and next step;
- existing safety, testing, and delivery requirements remain intact.

Start a new Codex run because the instruction chain is rebuilt at session start. Use this read-only verification prompt:

```text
Read the applicable instruction files and project overview. List the current target, confirmed status, main risks, authoritative inputs, and next step. Distinguish read facts from unverified assumptions. Do not modify files.
```

When multiple projects are in scope, repeat from a second project root. Success means shared global guidance remains shared while project-specific goals and terminology do not leak across workspaces.

## Route Ongoing Maintenance

This Skill initializes or repairs the structure. It does not maintain status after every conversation. When a milestone finishes or the user prepares to switch conversations, models, devices, or collaborators, use `$checkpoint-codex-workspace`.

## Stop Conditions

Stop and ask for direction when:

- the project root or Codex home cannot be determined safely;
- another project is discussed but its root was not explicitly included;
- existing rules conflict and resolution requires a policy decision;
- a target contains user changes that cannot be preserved with a narrow merge;
- the requested output would expose credentials, private data, or another project's context;
- validation shows Codex is loading a different override or workspace root than expected.

## Boundaries

- Do not claim that project files provide model memory, permission isolation, account migration, backups, or guaranteed Token savings.
- Do not edit `config.toml`, set `CODEX_HOME`, delete overrides, install Skills, or publish files unless explicitly authorized.
- Do not create a script for a one-time direct edit.
- Do not copy a user's entire private `AGENTS.md` into a public repository. Distill behavior, remove personal facts, and preserve a concise instruction budget.
- Use current official Codex documentation for instruction discovery and Skill packaging.
