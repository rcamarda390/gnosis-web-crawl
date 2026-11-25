---
title: "Use Agent Skills in VS Code: Create a skill"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/agent-skills.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use Agent Skills in VS Code: Create a skill."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills-5.md
---

# Use Agent Skills in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/agent-skills.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use Agent Skills in VS Code: Create a skill.

## Create a skill

Use the Agent Customizations editor to create the skill's directory and SKILL.md file in a location supported by your selected harness. Choose Workspace to share the skill with your project or User to use it across your workspaces.

1. Select the intended harness, run Chat: Open Customizations from the Command Palette (kb(workbench.action.showCommands)), and select Skills. In the Agents window, you can also select Customizations in the sidebar.

1. Select New Skill (plus icon) next to Workspace to store the skill in your project, or next to User to use it across your workspaces.

Screenshot of the Agent Customizations editor, showing the Skills tab and the dropdown to create a new skill.

1. Choose a location if prompted, and enter a skill name, such as test-changes. The editor offers locations for the selected harness. See Skill locations for details.

1. In the generated SKILL.md file, describe what the skill does, when to use it, and the instructions to follow. For example:

    ```markdown
    ---
    name: test-changes
    description: Run relevant project tests and report the results. Use when validating a code change.
    ---

    # Test changes

    1. Identify the tests that cover the changed code.
    1. Run them using the test commands documented in this repository.
    1. Report what passed, what failed, and any checks you couldn't run.
    ```

    Keep name consistent with the skill directory name. For additional fields, see the file format reference.

1. If the skill needs scripts, templates, or examples, add them to its directory and reference them from SKILL.md.

    Use Markdown links or #file: references with paths relative to SKILL.md, such as [test template](https://code.visualstudio.com/docs/agent-customization/test-template.js) or #file:./test-template.js.

1. Save the files and verify the skill.

## Create a skill (cont. 1)

If you prefer to create files directly, create a directory for the skill in a supported skill location and save its instructions as SKILL.md. Keep the directory name consistent with the frontmatter name, then verify the skill in the same way.

## Generate a skill with AI

Instead of writing the file yourself, ask the agent to create a skill in a chat with your intended harness. Describe the task, when the skill should apply, and where to store it. For example:

```prompt
Create a project skill named test-changes in a location supported by this harness. It should identify and run the relevant tests for a code change using this repository's documented commands, then report what passed, failed, or wasn't run. Include a description of when to use the skill.
```

You can also ask the agent to turn a process from the current conversation into a skill, such as "create a skill from how we just debugged that." Review the generated instructions, file locations, and supporting resources, then verify the skill.

## Use skills as slash commands

Skills can appear as slash commands in chat and can be loaded automatically when the request matches their description. Type / in the chat input field to see available skills and prompts, and select a skill to invoke it. You can add context after the command, such as /test-changes for the authentication update.

Use the user-invocable and disable-model-invocation frontmatter properties to control how each skill is accessed:

| Configuration | Slash command | Auto-loaded by Copilot | Use case |
|---|---|---|---|
| Default (both properties omitted) | Yes | Yes | General-purpose skills |
| user-invocable: false | No | Yes | Background knowledge skills that the model loads when relevant |
| disable-model-invocation: true | Yes | No | Skills you only want to run on demand |
| Both set | No | No | Disabled skills |
