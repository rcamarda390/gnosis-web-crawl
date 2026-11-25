---
title: "Task Provider: Task provider"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/task-provider.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Task Provider: Task provider."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-task-provider.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-task-provider-3.md
---

# Task Provider

> Source: https://code.visualstudio.com/api/extension-guides/task-provider.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Task Provider: Task provider.

## Task provider

Analogous to language providers that let extensions support code completion, an extension can register a task provider to compute all available tasks. This is done using the vscode.tasks namespace as shown in the following code snippet:

```ts
import * as vscode from 'vscode';

let rakePromise: Thenable<vscode.Task[]> | undefined = undefined;
const taskProvider = vscode.tasks.registerTaskProvider('rake', {
  provideTasks: () => {
    if (!rakePromise) {
      rakePromise = getRakeTasks();
    }
    return rakePromise;
  },
  resolveTask(_task: vscode.Task): vscode.Task | undefined {
		const task = _task.definition.task;
		// A Rake task consists of a task and an optional file as specified in RakeTaskDefinition
		// Make sure that this looks like a Rake task by checking that there is a task.
		if (task) {
			// resolveTask requires that the same definition object be used.
			const definition: RakeTaskDefinition = <any>_task.definition;
			return new vscode.Task(definition, _task.scope ?? vscode.TaskScope.Workspace, definition.task, 'rake', new vscode.ShellExecution(`rake ${definition.task}`));
		}
		return undefined;  }
});
```

## Task provider (cont. 1)

Like provideTasks, the resolveTask method is called by VS Code to get tasks from the extension. resolveTask can be called instead of provideTasks, and is intended to provide an optional performance increase for providers that implement it. For example, if a user has a keybinding that runs an extension provided task, it would be better for VS Code to call resolveTask for that task provider and just get the one task quickly instead of having to call provideTasks and wait for the extension to provide all of its tasks. It is good practice to have a setting that allows users to turn off individual task providers, so this is common. A user might notice that tasks from a specific provider are slower to get and turn off the provider. In this case, the user might still reference some of the tasks from this provider in their tasks.json. If resolveTask is not implemented, then there will be a warning that the task in their tasks.json was not created. With resolveTask an extension can still provide a task for the task defined in tasks.json.

The getRakeTasks implementation does the following:

- Lists all rake tasks defined in a Rakefile using the rake -AT -f Rakefile command for each workspace folder.
- Parses the stdio output.
- For every listed task, creates a vscode.Task implementation.

Since a Rake task instantiation needs a task definition as defined in the package.json file, VS Code also defines the structure using a TypeScript interface like this:

```typescript
interface RakeTaskDefinition extends vscode.TaskDefinition {
  /**
   * The task name
   */
  task: string;

  /**
   * The rake file containing the task
   */
  file?: string;
}
```

Assuming that the output comes from a task called compile in the first workspace folder, the corresponding task creation then looks like this:

## Task provider (cont. 2)

```typescript
let task = new vscode.Task(
  { type: 'rake', task: 'compile' },
  vscode.workspace.workspaceFolders[0],
  'compile',
  'rake',
  new vscode.ShellExecution('rake compile')
);
```

For every task listed in the output, a corresponding VS Code task is created using the above pattern and then returns the array of all tasks from the getRakeTasks call.

The ShellExecution executes the rake compile command in the shell that is specific for the OS (for example under Windows the command would be executed in PowerShell, under Ubuntu it'd be executed in bash). If the task should directly execute a process (without spawning a shell), vscode.ProcessExecution can be used. ProcessExecution has the advantage that the extension has full control over the arguments passed to the process. Using ShellExecution makes use of the shell command interpretation (like wildcard expansion under bash). If the ShellExecution is created with a single command line, then the extension needs to ensure proper quoting and escaping (for example to handle whitespace) inside the command.
