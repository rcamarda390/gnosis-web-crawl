---
title: "Bundling Extensions: Tests"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/working-with-extensions/bundling-extension.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Bundling Extensions: Tests."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-bundling-extension.md
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-bundling-extension-4.md
---

# Bundling Extensions

> Source: https://code.visualstudio.com/api/working-with-extensions/bundling-extension.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Bundling Extensions: Tests.

## Tests

Extension authors often write unit tests for their extension source code. With the correct architectural layering, where the extension source code doesn't depend on tests, the webpack and esbuild produced bundle shouldn't contain any test code. To run unit tests, only a simple compile is necessary.

Merge these entries into the scripts section in package.json:

```json
"scripts": {
    "compile-tests": "tsc -p . --outDir out",
    "pretest": "npm run compile-tests",
    "test": "vscode-test"
}
```

 The compile-tests script uses the TypeScript compiler to compile the extension into the out folder. With that intermediate JavaScript available, the following snippet for launch.json is enough to run tests.

```json
{
    "name": "Extension Tests",
    "type": "extensionHost",
    "request": "launch",
    "runtimeExecutable": "${execPath}",
    "args": [
        "--extensionDevelopmentPath=${workspaceFolder}",
        "--extensionTestsPath=${workspaceFolder}/out/test"
    ],
    "outFiles": [
        "${workspaceFolder}/out/test/**/*.js"
    ],
    "preLaunchTask": "npm: compile-tests"
}
```

This configuration for running tests is the same for non-bundled extensions. There is no reason to bundle unit tests because they are not part of the published portion of an extension.

## Publishing

Before publishing, you should update the .vscodeignore file. Everything that's now bundled into the dist/extension.js file can be excluded, usually the out folder (in case you didn't delete it yet) and most importantly, the node_modules folder.

A typical .vscodeignore file looks like this:

```bash
.vscode
node_modules
out/
src/
tsconfig.json
webpack.config.js
esbuild.js
```

## Migrate an existing extension

Migrating an existing extension to use esbuild or webpack is easy and similar to the getting started guide above. A real world sample that adopted webpack is the VS Code's References view through this [pull request](https://github.com/microsoft/vscode-references-view/pull/50).

There you can see:

* Add esbuild resp. webpack, webpack-cli, and ts-loader as devDependencies.
* Update npm scripts to use the bundlers as shown above
* Update the task configuration tasks.json file.
* Add and tweak the esbuild.js or webpack.config.js build file.
* Update .vscodeignore to exclude node_modules and intermediate output files.
* Enjoy an extension that installs and loads much faster!

## Troubleshooting

### Minification

Bundling in production mode also performs code minification. Minification compacts source code by removing whitespace and comments and by changing variable  and function names into something ugly but short. Source code that uses Function.prototype.name works differently and so you might have to disable minification.

### webpack critical dependencies

When running webpack, you might encounter a warning like Critical dependencies: the request of a dependency is an expression. Such warnings must be taken seriously and likely your bundle won't work. The message means that webpack cannot statically determine how to bundle some dependency. This is usually caused by a dynamic require statement, for example require(someDynamicVariable).

To address the warning, you should either:

* Try to make the dependency static so that it can be bundled.
* Exclude that dependency via the externals configuration. Also make sure that those JavaScript files aren't excluded from the packaged extension, using a negated [glob pattern](https://code.visualstudio.com/docs/editor/glob-patterns) in .vscodeignore, for example !node_modules/mySpecialModule.

## Next steps

* [Extension Marketplace](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) - Learn more about VS Code's public Extension Marketplace.
* [Testing Extensions](by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-testing-extension.md) - Add tests to your extension project to ensure high quality.
* [Continuous Integration](by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-continuous-integration.md) - Learn how to run extension CI builds on Azure Pipelines.
