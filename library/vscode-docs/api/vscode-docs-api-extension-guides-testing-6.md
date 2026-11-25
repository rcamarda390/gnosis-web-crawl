---
title: "Testing API: Publish-only controllers"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/testing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Testing API: Publish-only controllers."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-testing.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-testing-5.md
---

# Testing API

> Source: https://code.visualstudio.com/api/extension-guides/testing.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Testing API: Publish-only controllers.

## Publish-only controllers

The presence of run profiles is optional. A controller is allowed to create tests, call createTestRun outside of the runHandler, and update tests' states in the run without having a profile. The common use case for this are controllers who load their results from an external source, like CI or summary files.

In this case, these controllers should usually pass the optional name argument to createTestRun, and false for the persist argument. Passing false here instructs VS Code not to retain the test result, like it would for runs in the editor, since these results can be reloaded from an external source externally.

```ts
const controller = vscode.tests.createTestController('myCoverageFileTests', 'Coverage File Tests');

vscode.commands.registerCommand('myExtension.loadTestResultFile', async file => {
  const info = await readFile(file);

  // set the controller items to those read from the file:
  controller.items.replace(readTestsFromInfo(info));

  // create your own custom test run, then you can immediately set the state of
  // items in the run and end it to publish results:
  const run = controller.createTestRun(new vscode.TestRunRequest(), path.basename(file), false);
  for (const result of info) {
    if (result.passed) {
      run.passed(result.item);
    } else {
      run.failed(result.item, new vscode.TestMessage(result.message));
    }
  }
  run.end();
});
```

## Migrating from the Test Explorer UI

If you have an existing extension using the Test Explorer UI, we suggest you migrate to the native experience for additional features and efficiency. We've put together a repo with an example migration of the Test Adapter sample in its [Git history](https://github.com/connor4312/test-controller-migration-example/commits/master). You can view each step by selecting the commit name, starting from  [1] Create a native TestController.

In summary, the general steps are:

1. Instead of retrieving and registering a TestAdapter with the Test Explorer UI's TestHub, call const controller = vscode.tests.createTestController(...).

1. Rather than firing testAdapter.tests when you discover or rediscover tests, instead create and push tests into controller.items, for example by calling controller.items.replace with an array of discovered tests that are created by calling vscode.test.createTestItem. Note that, as tests change, you can mutate properties on the test item and update their children, and changes will be reflected automatically in VS Code's UI.

1. To load tests initially, instead of waiting for a testAdapter.load() method call, set controller.resolveHandler = () => { /* discover tests */ }. See more information around how test discovery works in Discovering Tests.

1. To run tests, you should create a Run Profile with a handler function that calls const run = controller.createTestRun(request). Instead of firing a testStates event, pass TestItems to methods on the run to update their state.

## Additional contribution points

The testing/item/context [menu contribution point](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) may be used to add menu items to Tests in the Test Explorer view. Place menu items in the inline group to have them inline. All other menu item groups will be displayed in a context menu accessible using the mouse right-click.

Additional [context keys](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md) are available in the when clauses of your menu items: testId, controllerId, and testItemHasUri. For more complex when scenarios, where you want actions to be optionally available for different Test Items, consider using the [in conditional operator](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md).

If you want to reveal a test in the Explorer, you can pass the test to the command vscode.commands.executeCommand('vscode.revealTestInExplorer', testItem).
