---
title: "Testing Extensions: Testing Workspace Trust behavior"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/working-with-extensions/testing-extension.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Testing Extensions: Testing Workspace Trust behavior."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-testing-extension.md
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-testing-extension-4.md
---

# Testing Extensions

> Source: https://code.visualstudio.com/api/working-with-extensions/testing-extension.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Testing Extensions: Testing Workspace Trust behavior.

## Testing Workspace Trust behavior

If your extension declares capabilities.untrustedWorkspaces in package.json, add integration tests for both trusted and untrusted workspaces. You can't programmatically grant or revoke Workspace Trust from an extension test. Use separate test runs for trusted and untrusted states.

When using @vscode/test-cli, define separate test configurations so you can run each trust state independently:

- trustedWorkspaceTests: Gives you a baseline run where trust restrictions are not applied. This helps verify your extension's full-feature behavior and catch regressions in the trusted path.
- untrustedWorkspaceTests: Verifies Restricted Mode behavior with Workspace Trust still enabled. Using a dedicated --user-data-dir prevents previously persisted trust decisions from making this run accidentally trusted.

Because each configuration has its own label, you can run them independently (for example, vscode-test --label trustedWorkspaceTests and vscode-test --label untrustedWorkspaceTests) or run both in sequence.

```js
// .vscode-test.js
const { defineConfig } = require('@vscode/test-cli');
const path = require('path');

module.exports = defineConfig([
  {
    label: 'trustedWorkspaceTests',
    files: 'out/test/**/*.test.js',
    workspaceFolder: './test/fixtures/trusted-workspace',
    // Optional: disables Workspace Trust for this run
    launchArgs: ['--disable-workspace-trust'],
  },
  {
    label: 'untrustedWorkspaceTests',
    files: 'out/test/**/*.test.js',
    workspaceFolder: './test/fixtures/untrusted-workspace',
    // Keep Workspace Trust enabled and isolate user data for deterministic runs
    launchArgs: [
      '--user-data-dir',
      path.join(__dirname, '.vscode-test', 'user-data-untrusted'),
    ],
  },
]);
```

In your tests, assert trust-aware behavior by checking vscode.workspace.isTrusted:

## Testing Workspace Trust behavior (cont. 1)

```ts
import * as assert from 'assert';
import * as vscode from 'vscode';

suite('Workspace Trust Tests', () => {
  test('extension behavior changes by trust state', async () => {
    const isFeatureAvailable = await vscode.commands.executeCommand<boolean>(
      'myExtension.isRestrictedFeatureEnabled'
    );

    if (vscode.workspace.isTrusted) {
      assert.strictEqual(isFeatureAvailable, true);
    } else {
      assert.strictEqual(isFeatureAvailable, false);
    }
  });
});
```

For more information on how to declare trust requirements in your extension manifest and how to use the vscode.workspace.isTrusted API, see the [Workspace Trust Extension Guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-workspace-trust.md).

## Next steps

- [Continuous Integration](by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-continuous-integration.md) - Run your extension tests in a Continuous Integration service such as Azure DevOps.
- [Workspace Trust Extension Guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-workspace-trust.md) - Learn how to declare and handle workspace trust in your extension.
