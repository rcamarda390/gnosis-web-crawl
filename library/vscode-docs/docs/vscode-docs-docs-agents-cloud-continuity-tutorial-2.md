---
title: "Tutorial: Continue a cloud agent session in your terminal: 3. Continue in the Copilot CLI"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/cloud-continuity-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Tutorial: Continue a cloud agent session in your terminal: 3. Continue in the Copilot CLI."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-cloud-continuity-tutorial.md
---

# Tutorial: Continue a cloud agent session in your terminal

> Source: https://code.visualstudio.com/docs/agents/cloud-continuity-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tutorial: Continue a cloud agent session in your terminal: 3. Continue in the Copilot CLI.

## 3. Continue in the Copilot CLI

You can connect and interact with Copilot agents sessions from different Copilot clients. In this section, you use the Copilot CLI to continue working with the cloud session you started in VS Code. Alternatively, use another supported Copilot client, like the Copilot app.

You can use the same computer or another computer with Copilot CLI installed.

1. If you haven't signed in to the CLI, run:

    ```shell
    copilot login
    ```

    Sign in with the same GitHub account you used to start the cloud session.

1. Type /sessions to view the list of sessions. Use kbstyle(right) to select the Remote tab.

1. Choose the cloud session you started in VS Code. Match its title and repository to the task from the previous section.

Screenshot of the Copilot CLI connecting to the cloud session.

1. Wait for the connection, then check that the conversation includes your repository exploration prompt and the agent's progress or findings.

Screenshot of the Copilot CLI showing the ongoing conversation in the cloud session.

1. Observe that the terminal now shows the ongoing conversation and the agent's progress. You can continue interacting with the agent as if you were in the original client.

    The terminal is another client for the same session. Repository access and agent tools still run in the cloud environment, not in your terminal's current directory. You don't need a local clone.

If you already know the session ID or task ID, you can connect directly with copilot --connect=<session-or-task-id>. For details, see the [CLI command-line options](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference#command-line-options).

If you can't find or connect to the session:

## 3. Continue in the Copilot CLI (cont. 1)

* Check that both applications use the same account and that your account has cloud session access.
* Run copilot --help to check for --connect. If it's missing, update the CLI using the installation instructions.
* Reopen the original session in VS Code and check its connection state. A saved transcript doesn't guarantee that the cloud environment is available for live work.

## 4. Continue without repeating the context

After the agent finishes its exploration, enter this follow-up in the connected CLI session:

```prompt
Turn the second improvement you suggested into a short implementation plan.
Identify the affected files, acceptance criteria, and verification steps.
Don't implement the change, install dependencies, execute project code,
or create issues or pull requests.
```

The agent uses the earlier conversation to identify the suggestion. You don't need to paste the repository summary or start another task.

Review the result:

* Confirm that the plan addresses the second suggestion from the original response.
* Open the cited files on GitHub.com and check that they support the explanation.
* Check that the acceptance criteria describe an observable outcome and that proposed verification steps are labeled as steps to run, not tests that already passed.

You have explored a repository in VS Code and continued the same cloud-hosted task from your terminal. You can also reopen the original session in the Agents window to continue there.

## Next steps

* [Manage cloud sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md) to learn about reconnecting, reviewing work, and finishing a session.
* [Create an automation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md) for recurring work such as a repository digest. An automation starts new runs from a saved prompt rather than keeping this interactive session running.
