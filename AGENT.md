# Agent Guidance — MCP server & Azure DevOps Open WebUI project

Purpose
- Clarify how the MCP (MCP/Azure DevOps integration) is used in this repository.
- State the convention that all MCP/DevOps work items referenced by this agent relate to the Azure DevOps "Open WebUI" project.

Scope
- This file documents agent conventions only; it does not replace official project documentation or Azure DevOps policies.
- Use for agent behaviors, automated tasks, and when creating work items via the MCP bridge.

Conventions
- Default project: Open WebUI (Azure DevOps). When creating or linking work items, assume the target project is **Open WebUI** unless the user explicitly specifies otherwise.
- Parent epics: Prefer the established Open WebUI backlog epics (e.g., epic IDs already in the project). If no fitting epic exists, create a Product Backlog Item (PBI) under the same project and link it to the relevant backlog.
- Work item linking: When creating tasks, add `Related` links to the Open WebUI backlog item and set the appropriate parent-child relation.

MCP usage notes
- The agent uses the MCP (Azure DevOps bridge) to create/search/update work items. MCP calls should include the project context `Open WebUI` unless overridden.
- When the MCP call times out or fails, the agent must report the error and provide manual instructions for creating the work item in Azure DevOps.

What to include in a new PBI/Task
- Short title
- User-provided description (verbatim block when present)
- Explicit acceptance criteria (bullet list)
- Suggested parent (existing epic ID) or request to create a new PBI
- Links to repository files or compose changes that implement the ticket

Where to find more info
- Repo: technical rollout notes in `technical_rollout_notes_open_web_ui.md` for architecture/context
- Backlog: Azure DevOps project named "Open WebUI"

Contact
- If unsure which project to use, ask the user to confirm. If the user is unavailable, default to `Open WebUI` and document the assumption in the created work item.

Communicating work item links in chat
- When referencing a work item created or found, provide the link in markdown format: `[ID description](url)`.
- Format: `**[Type ID](link)** — Title`
  - Example: `**[PBI 365](https://dev.azure.com/...)** — Provide small 3B-parameter Ollama model for fast local tasks`
- Include the link in the summary/confirmation message after creating or updating a work item.
- This helps the user quickly navigate to the work item in Azure DevOps.

— End of agent guidance —
