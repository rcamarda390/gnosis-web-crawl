---
title: "Use Agent Skills in VS Code: Example skills"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/agent-skills.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use Agent Skills in VS Code: Example skills."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills-8.md
---

# Use Agent Skills in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/agent-skills.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use Agent Skills in VS Code: Example skills.

## Example skills

The following examples demonstrate different types of skills you can create.

<details>
<summary>Example: Web application testing skill</summary>

````markdown
---
name: webapp-testing
description: Guide for testing web applications using Playwright. Use this when asked to create or run browser-based tests.
---

# Web Application Testing with Playwright

This skill helps you create and run browser-based tests for web applications using Playwright.

## When to use this skill

Use this skill when you need to:
- Create new Playwright tests for web applications
- Debug failing browser tests
- Set up test infrastructure for a new project

## Creating tests

1. Review the [test template](./test-template.js) for the standard test structure
2. Identify the user flow to test
3. Create a new test file in the `tests/` directory
4. Use Playwright's locators to find elements (prefer role-based selectors)
5. Add assertions to verify expected behavior

## Running tests

To run tests locally:
```bash
npx playwright test
```

To debug tests:
```bash
npx playwright test --debug
```

## Best practices

- Use data-testid attributes for dynamic content
- Keep tests independent and atomic
- Use Page Object Model for complex pages
- Take screenshots on failure

To check the skill, run `/webapp-testing for the login page`. Confirm that the result identifies the relevant test file, uses the project test command, and reports whether the test passed.
````

</details>

<details>
<summary>Example: GitHub Actions debugging skill</summary>

## Example skills (cont. 1)

````markdown
---
name: github-actions-debugging
description: Guide for debugging failing GitHub Actions workflows. Use this when asked to debug failing GitHub Actions workflows.
---

# GitHub Actions Debugging

This skill helps you debug failing GitHub Actions workflows in pull requests.

## Process

1. Use the `list_workflow_runs` tool to look up recent workflow runs for the pull request and their status
2. Use the `summarize_job_log_failures` tool to get an AI summary of the logs for failed jobs
3. If you need more information, use the `get_job_logs` or `get_workflow_run_logs` tool to get the full failure logs
4. Try to reproduce the failure locally in your environment
5. Fix the failing build and verify the fix before committing changes

## Common issues

- **Missing environment variables**: Check that all required secrets are configured
- **Version mismatches**: Verify action versions and dependencies are compatible
- **Permission issues**: Ensure the workflow has the necessary permissions
- **Timeout issues**: Consider splitting long-running jobs or increasing timeout values
````

</details>

## How Copilot uses skills

Skills load content progressively to keep your context efficient. Here is an example of how Copilot uses the webapp-testing skill:

1. Discovery: Copilot reads the skill's name and description from the YAML frontmatter. When you ask "help me test the login page", Copilot matches this to the webapp-testing skill based on its description.

2. Instructions loading: Copilot loads the SKILL.md body into its context, giving it access to the detailed testing procedures and guidelines. You can also trigger this step directly by typing /webapp-testing in chat.

3. Resource access: As Copilot works through the instructions, it accesses additional files in the skill directory, such as test-template.js or example scenarios, only when it references them. If a file isn't referenced in the instructions, it won't be loaded.

This three-level loading system means you can install many skills without consuming context. Copilot loads only what is relevant for each task.

Skills that opt in to a forked context follow the same discovery step, but their instructions and any files they read are loaded into a separate subagent. Only the skill's final result is returned to the parent agent.
