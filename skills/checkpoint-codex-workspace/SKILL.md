---
name: checkpoint-codex-workspace
description: Prepare a verified project checkpoint before starting a new Codex conversation, changing models or devices, handing work to another person or agent, or closing a milestone. Use when current status, risks, authoritative files, decisions, and the next step must be distilled into the project overview without copying the full chat or rewriting stable AGENTS.md rules.
---

# Checkpoint Codex Workspace

Create a concise, confirmed recovery point so another conversation or collaborator can continue from project files instead of reconstructing the full chat history.

## Inputs

Read only:

- applicable project `AGENTS.md` files;
- the current project overview;
- authoritative materials changed by the current milestone;
- an explicit handoff target when the user named one.

Do not scan the entire workspace to recreate conversation history.

## Workflow

### 1. Establish checkpoint purpose

Identify whether this checkpoint is for:

- a completed milestone;
- a new conversation or model;
- a collaborator or external agent handoff;
- a device or workspace move;
- recovery from stale or conflicting project state.

If the purpose changes what must be recorded, ask one focused question. Otherwise continue with a conservative assumption and state it.

### 2. Compare current state with authoritative evidence

Separate information into:

- confirmed facts that changed;
- still-valid existing state;
- superseded state to replace;
- unresolved questions or risks;
- temporary logs and exploratory ideas that should not enter the overview;
- stable new rules that may belong in `AGENTS.md` but require separate confirmation.

Do not treat a tool command finishing as evidence that the project goal was achieved. Require the project's success signal.

### 3. Propose the minimal update

Before writing, show the exact overview sections to update and summarize the old and new meaning. Preserve valid history, replace stale state in place, and avoid appending a chronological transcript.

Wait for confirmation. Updating `AGENTS.md`, changing project goals, or changing acceptance criteria requires explicit approval even when the overview update is approved.

### 4. Write and reread

Update only confirmed fields such as:

- current target and stage;
- completed and remaining work;
- blockers and risks;
- confirmed decisions;
- authoritative file paths;
- the single most useful next step;
- handoff status when relevant.

Refresh the last-updated date. Reread the affected sections and check for contradictions, duplicated headings, stale next steps, broken paths, or accidental private data.

### 5. Produce a recovery prompt

Return a short read-only prompt tailored to the project:

```text
Read the applicable AGENTS.md files and the project overview. Then report the current target, confirmed status, main risks, authoritative inputs, and next step. Distinguish file-backed facts from assumptions. Do not modify files until the summary is confirmed.
```

For a collaborator handoff, also report:

- what the receiver is allowed to change;
- what must not be changed;
- the expected deliverable;
- mechanical acceptance criteria;
- stop conditions and the required return format.

### 6. Verify recovery

Start a fresh conversation from the intended project root and run the recovery prompt. Success requires all five fields to be correct: target, status, risks, authoritative inputs, and next step. Also verify that another project's rules or stale decisions do not appear.

If recovery fails, fix the source project files and rerun the check. Do not compensate by pasting the full old conversation into the new one.

## When No Write Is Needed

Do not edit the overview when the milestone produced no confirmed state change. Return the recovery prompt and explain that the current entry remains sufficient.

## Boundaries

- Do not copy full chats, raw terminal logs, temporary errors, or speculative plans into the overview.
- Do not claim automatic permanent memory, guaranteed context savings, or complete machine migration.
- Do not move credentials, account state, browser sessions, dependencies, or private environment configuration.
- Do not publish, push, send, or hand off files externally without explicit authorization.
- Do not create a third recovery Skill when the read-only recovery prompt is sufficient.
