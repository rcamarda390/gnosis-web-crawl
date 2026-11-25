---
title: "Web Extensions: Using ESBuild (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/web-extensions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Web Extensions: Using ESBuild (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-web-extensions.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-web-extensions-11.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-web-extensions-13.md
---

# Web Extensions

> Source: https://code.visualstudio.com/api/extension-guides/web-extensions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Web Extensions: Using ESBuild (cont. 2).

## Using ESBuild (cont. 2)

The build script does the following:
- It creates a build context with esbuild. The context is configured to:
  - Bundle the code in src/web/extension.ts into a single file dist/web/extension.js.
  - Bundle all tests, including the test runner (mocha) into a single file dist/web/test/suite/extensionTests.js.
  - Minify the code if the --production flag was passed.
  - Generate source maps unless the --production flag was passed.
  - Exclude the 'vscode' module from the bundle (since it's provided by the VS Code runtime).
  - creates polyfills for process and buffer
  - Use the esbuildProblemMatcherPlugin plugin to report errors that prevented the bundler to complete. This plugin emits the errors in a format that is detected by the esbuild problem matcher with also needs to be installed as an extension.
  - Use the testBundlePlugin to implement a test main file (extensionTests.js) that references all tests files and the mocha test runner mochaTestRunner.js
- If the --watch flag was passed, it starts watching the source files for changes and rebuilds the bundle whenever a change is detected.

esbuild can work directly with TypeScript files. However, esbuild simply strips off all type declarations without doing any type checks.
Only syntax error are reported and can cause esbuild to fail.

For that reason, we separately run the TypeScript compiler (tsc) to check the types, but without emitting any code (flag --noEmit).

## Using ESBuild (cont. 3)

The scripts section in package.json now looks like that
```json
  "scripts": {
    "vscode:prepublish": "npm run package-web",
    "compile-web": "npm run check-types && node esbuild.js",
    "watch-web": "npm-run-all -p watch-web:*",
    "watch-web:esbuild": "node esbuild.js --watch",
    "watch-web:tsc": "tsc --noEmit --watch --project tsconfig.json",
    "package-web": "npm run check-types && node esbuild.js --production",
    "check-types": "tsc --noEmit",
    "pretest": "npm run compile-web",
    "test": "vscode-test-web --browserType=chromium --extensionDevelopmentPath=. --extensionTestsPath=dist/web/test/suite/extensionTests.js",
    "run-in-browser": "vscode-test-web --browserType=chromium --extensionDevelopmentPath=. ."
  }
```

npm-run-all is a node module that runs scripts in parallel whose name match a given prefix. For us, it runs the watch-web:esbuild and watch-web:tsc scripts. You need to add npm-run-all to the devDependencies section in package.json.

## Using ESBuild (cont. 4)

The following tasks.json files gives you separate terminals for each watch task:
```json
{
	"version": "2.0.0",
	"tasks": [
		{
			"label": "watch-web",
			"dependsOn": [
				"npm: watch-web:tsc",
				"npm: watch-web:esbuild"
			],
			"presentation": {
				"reveal": "never"
			},
			"group": {
				"kind": "build",
				"isDefault": true
			},
			"runOptions": {
				"runOn": "folderOpen"
			}
		},
		{
			"type": "npm",
			"script": "watch-web:esbuild",
			"group": "build",
			"problemMatcher": "$esbuild-watch",
			"isBackground": true,
			"label": "npm: watch-web:esbuild",
			"presentation": {
				"group": "watch",
				"reveal": "never"
			}
		},
		{
			"type": "npm",
			"script": "watch-web:tsc",
			"group": "build",
			"problemMatcher": "$tsc-watch",
			"isBackground": true,
			"label": "npm: watch-web:tsc",
			"presentation": {
				"group": "watch",
				"reveal": "never"
			}
		},
		{
			"label": "compile",
			"type": "npm",
			"script": "compile-web",
			"problemMatcher": [
				"$tsc",
				"$esbuild"
			]
		}
	]
}
```

This is the mochaTestRunner.js referenced in the esbuild build script:
```ts
// Imports mocha for the browser, defining the `mocha` global.
import 'mocha/mocha';

mocha.setup({
	ui: 'tdd',
	reporter: undefined
});

export function run(): Promise<void> {

	return new Promise((c, e) => {
		try {
			// Run the mocha test
			mocha.run(failures => {
				if (failures > 0) {
					e(new Error(`${failures} tests failed.`));
				} else {
					c();
				}
			});
		} catch (err) {
			console.error(err);
			e(err);
		}
	});
}
```
