---
title: "Integrate with External Tools via Tasks: Run behavior"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/tasks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrate with External Tools via Tasks: Run behavior."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks-7.md
---

# Integrate with External Tools via Tasks

> Source: https://code.visualstudio.com/docs/debugtest/tasks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrate with External Tools via Tasks: Run behavior.

## Run behavior

You can specify a task's run behaviors using the runOptions property:

* reevaluateOnRerun: Controls how variables are evaluated when a task is executed through the Rerun Last Task command. The default is true, meaning that variables will be reevaluated when a task is rerun. When set to false the resolved variable values from the previous run of the task will be used.
* runOn: Specifies when a task is run.
  * default - The task will only be run when executed through the Run Task command.
  * folderOpen: The task will be run when the containing folder is opened. See also how you can control automatic task execution.

* instanceLimit: The number of instances of the task that are allowed to run simultaneously. The default value is 1.

* instancePolicy: Determines what happens when a task has reached its instanceLimit. Can be set to:
  * prompt - Prompt the user which instance to terminate (default).
  * silent - Don't start a new instance (silent).
  * terminateNewest - Terminate the newest running instance.
  * terminateOldest - Terminate the oldest running instance.
  * warn - Don't start a new instance (show warning).

## Control automatic task execution

The setting(task.allowAutomaticTasks) setting controls whether tasks with "runOn": "folderOpen" are allowed to run automatically when you open a workspace. Automatic tasks never run in an [untrusted workspace](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md), regardless of this setting.

The setting accepts two values:

* off (default): Don't run automatic tasks. If you haven't yet made a choice for the current workspace, you are prompted once to Allow or Disallow automatic tasks. If you select Disallow (or set the value to off explicitly), tasks won't run and you aren't prompted again.
* on: Always run automatic tasks when opening a trusted workspace, without prompting.

To configure the setting, add it to your user or workspace settings:

```json
{
    "task.allowAutomaticTasks": "off"
}
```

You can also change your choice at any time using the Tasks: Manage Automatic Tasks command from the Command Palette, and selecting between Allow Automatic Tasks and Disallow Automatic Tasks for the current workspace.

## Customizing auto-detected tasks

As mentioned above, you can customize auto-detected tasks in the tasks.json file. You usually do so to modify presentation properties or to attach a problem matcher to scan the task's output for errors and warnings. You can customize a task directly from the Run Task list by pressing the gear icon to the right to insert the corresponding task reference into the tasks.json file. Assume you have the following Gulp file to lint JavaScript files using ESLint (the file is taken from [https://github.com/adametry/gulp-eslint](https://github.com/adametry/gulp-eslint)):

```js
const gulp = require('gulp');
const eslint = require('gulp-eslint');

gulp.task('lint', () => {
    // ESLint ignores files with "node_modules" paths.
    // So, it's best to have gulp ignore the directory as well.
    // Also, Be sure to return the stream from the task;
    // Otherwise, the task may end before the stream has finished.
    return gulp.src(['**/*.js','!node_modules/**'])
        // eslint() attaches the lint output to the "eslint" property
        // of the file object so it can be used by other modules.
        .pipe(eslint())
        // eslint.format() outputs the lint results to the console.
        // Alternatively use eslint.formatEach() (see Docs).
        .pipe(eslint.format())
        // To have the process exit with an error code (1) on
        // lint error, return the stream and pipe to failAfterError last.
        .pipe(eslint.failAfterError());
});

gulp.task('default', ['lint'], function () {
    // This will only run if the lint task is successful...
});
```

Executing Run Task from the global Terminal menu will show the following picker:

Configure Task

Press the gear icon. This will create the following tasks.json file:
