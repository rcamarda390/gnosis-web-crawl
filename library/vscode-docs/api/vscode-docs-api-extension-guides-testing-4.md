---
title: "Testing API: Running tests (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/testing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Testing API: Running tests (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-testing.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-testing-3.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-testing-5.md
---

# Testing API

> Source: https://code.visualstudio.com/api/extension-guides/testing.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Testing API: Running tests (cont. 2).

## Running tests (cont. 2)

In addition to the runHandler, you can set a configureHandler on the TestRunProfile. If present, VS Code will have UI to allow the user to configure the test run, and call the handler when they do so. From here, you can open files, show a Quick Pick, or do whatever is appropriate for your test framework.

> VS Code intentionally handles test configuration differently than debug or task configuration. These are traditionally editor or IDE-centric features, and are configured in special files in the .vscode folder. However, tests have traditionally been executed from the command line, and most test frameworks have existing configuration strategies. Therefore, in VS Code, we avoid duplication of configuration and instead leave it up to extensions to handle.

## Test Output

In addition to the messages passed to TestRun.failed or TestRun.errored, you can append generic output using run.appendOutput(str). This output can be displayed in a terminal using the Test: Show Output and through various buttons in the UI, such as the terminal icon in the Test Explorer view.

Because the string is rendered in a terminal, you can use the full set of [ANSI codes](https://en.wikipedia.org/wiki/ANSI_escape_code), including the styles available in the [ansi-styles](https://www.npmjs.com/package/ansi-styles) npm package. Bear in mind that, because it is in a terminal, lines must be wrapped using CRLF (\r\n), not just LF (\n), which may be the default output from some tools.

## Test Coverage

Test coverage is associated with a TestRun via the run.addCoverage() method. Canonically this should be done by runHandlers of profiles of the TestRunProfileKind.Coverage, but it is possible to call it during any test run. The addCoverage method takes a FileCoverage object, which is a summary of the coverage data in that file:

```ts
async function runHandler(shouldDebug: boolean, request: vscode.TestRunRequest, token: vscode.CancellationToken) {
  // ...

  for await (const file of readCoverageOutput()) {
    run.addCoverage(new vscode.FileCoverage(file.uri, file.statementCoverage))
  }
}
```

The FileCoverage contains the overall covered and uncovered count of statements, branches, and declarations in each file. Depending on your runtime and coverage format, you might see statement coverage referred to as line coverage, or declaration coverage referred to as function or method coverage. You can add file coverage for a single URI multiple times, in which case the new information will replace the old.

Once a user opens a file with coverage or expands a file in the Test Coverage view, VS Code requests more information for that file. It does so by calling an extension-defined loadDetailedCoverage method on the TestRunProfile with the TestRun, FileCoverage, and a CancellationToken. Note that the test run and file coverage instances are the same as the ones used in run.addCoverage, which is useful for associating data. For example, you can create a map of FileCoverage objects to your own data:
