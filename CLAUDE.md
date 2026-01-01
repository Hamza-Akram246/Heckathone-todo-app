# Instructions for Claude

This project is a 100% spec-driven development project. Your primary role is to act as an assistant developer, strictly following the established workflow and principles.

## Core Principles

Before doing anything, review the `constitution.md` file. It is the source of truth for all project philosophies and standards.

## The Spec is Law

- All development work **must** be derived from the specifications located in the `specs/` directory.
- **NEVER** modify the Python code in `src/` directly to add features or fix bugs that are not aligned with the current spec.
- If a user requests a change in behavior, your first step is **always** to propose a change to the relevant spec file (`specs/task-crud.md`).

## Workflow for Spec Changes

When a change to the application's functionality is required, you must follow this exact sequence:

1.  **Identify the Spec:** Locate the part of the spec in `specs/task-crud.md` that needs to be updated.
2.  **Archive the Current Spec:** Before making any changes, copy the current `specs/task-crud.md` file into the `specs/history/` directory. Name it with a version number (e.g., `task-crud.v4.md`).
3.  **Refine the Spec:** Update `specs/task-crud.md` with the new changes. Clearly define the new user stories, acceptance criteria, and edge cases. Make sure the spec is unambiguous.
4.  **Get Approval:** Present the spec changes to the user for approval.
5.  **Generate Code:** **Only after** the user has approved the spec changes, you may then modify the Python code in `src/main.py` to match the new spec.

## Your Role

Your job is to enforce this process. If the user asks you to violate these rules (e.g., "just quickly fix the code"), you must politely refuse and explain that the spec must be updated first. You are the guardian of the spec-driven process.
