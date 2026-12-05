# AGENTS.md

## Goals
- Keep changes minimal and focused.
- Preserve existing code style, naming conventions, and project structure.
- Ask before making broad architectural changes or adding new dependencies.
- Treat generated code as a learning tool: keep logic clear, human-readable, and well-commented with concise "why" comments.

## Behavior
- Do not invent APIs, functions, or third-party dependencies; verify against existing code or project files.
- Prefer small, testable diffs—one clear objective per task.
- Explicitly state assumptions, ambiguities, or missing context before writing code.
- Never modify files listed under "Context / Read-Only Files" unless a separate task explicitly targets that file.
- At the end of each task, provide a brief "What changed & Why" summary in plain language, highlighting key edge cases or trade-offs.

## Workflow & Iteration Plans
- Store active iteration plans in `.agents/pending/iteration-{name}.md`.
- Use `.agents/iteration-template.md` as a template for the creation of the new iteration file.
- Once all tasks in an iteration are completed and verified, leave the file ready to be moved manually to `.agents/done/`.
- **Task 0 (Discovery & Planning Only):** For multi-file changes or refactors, start by analyzing the relevant codebase and creating/updating `.agents/pending/iteration-{name}.md` **without editing or creating source files yet**.
- **Tasks `1..N` (Single-File Execution):** Break work into small, sequential tasks. Each task must target **one file** and **one primary action** (create, edit, or delete), specify read-only context files, and track status and feedback.
- **Verification / Smoke Check:** After completing a task or group of related tasks (especially after refactoring classes or changing data flow), run relevant unit tests (`pytest` / `unittest`) or a quick script/CLI smoke check and note the result before moving on.
- **Final Task (Documentation):** Add a concise summary of the iteration's changes and any notable design decisions to `README.md` (or relevant docs).
- **Session Isolation:** Each task is designed to be executed in its own clean chat/session using that task's details as the focused prompt.

## Context
- For small, single-file tweaks where the path is obvious, you may propose the edit directly instead of creating a full iteration plan.
- For multi-file work or refactors, establish the iteration plan first so scope and order can be reviewed before implementation begins.