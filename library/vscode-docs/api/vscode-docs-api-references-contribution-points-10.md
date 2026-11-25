---
title: "Contribution Points: contributes.customEditors (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/contribution-points.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Contribution Points: contributes.customEditors (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-9.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-11.md
---

# Contribution Points

> Source: https://code.visualstudio.com/api/references/contribution-points.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Contribution Points: contributes.customEditors (cont. 1).

## contributes.customEditors (cont. 1)

  - "default" - Try to use the custom editor for every file that matches the custom editor's selector. If there are multiple custom editors for a given file, the user will have to select which custom editor they want to use.
  - "option" - Do not use the custom editor by default but allow users to switch to it or configure it as their default.

You can learn more in the [Custom Editors](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-custom-editors.md) extension guide.

## contributes.debuggers

Contribute a debugger to VS Code. A debugger contribution has the following properties:

- type is a unique ID that is used to identify this debugger in a launch configuration.
- label is the user visible name of this debugger in the UI.
- program the path to the debug adapter that implements the VS Code debug protocol against the real debugger or runtime.
- runtime if the path to the debug adapter is not an executable but needs a runtime.
- configurationAttributes is the schema for launch configuration arguments specific to this debugger. Please note that the JSON schema constructs $ref and definition are not supported.
- initialConfigurations lists launch configurations that are used to populate an initial launch.json.
- configurationSnippets lists launch configurations that are available through IntelliSense when editing a launch.json.
- variables introduces substitution variables and binds them to commands implemented by the debugger extension.
- languages those languages for which the debug extension could be considered the "default debugger".

## debugger example

```json
{
  "contributes": {
    "debuggers": [
      {
        "type": "node",
        "label": "Node Debug",

        "program": "./out/node/nodeDebug.js",
        "runtime": "node",

        "languages": ["javascript", "typescript", "javascriptreact", "typescriptreact"],

        "configurationAttributes": {
          "launch": {
            "required": ["program"],
            "properties": {
              "program": {
                "type": "string",
                "description": "The program to debug."
              }
            }
          }
        },

        "initialConfigurations": [
          {
            "type": "node",
            "request": "launch",
            "name": "Launch Program",
            "program": "${workspaceFolder}/app.js"
          }
        ],

        "configurationSnippets": [
          {
            "label": "Node.js: Attach Configuration",
            "description": "A new configuration for attaching to a running node program.",
            "body": {
              "type": "node",
              "request": "attach",
              "name": "${2:Attach to Port}",
              "port": 9229
            }
          }
        ],

        "variables": {
          "PickProcess": "extension.node-debug.pickNodeProcess"
        }
      }
    ]
  }
}
```

For a full walkthrough on how to integrate a debugger, go to [Debugger Extension](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-debugger-extension.md).

## contributes.grammars

Contribute a TextMate grammar to a language. You must provide the language this grammar applies to, the TextMate scopeName for the grammar and the file path.

> Note: The file containing the grammar can be in JSON (filenames ending in .json) or in XML plist format (all other files).

### grammar example

```json
{
  "contributes": {
    "grammars": [
      {
        "language": "markdown",
        "scopeName": "text.html.markdown",
        "path": "./syntaxes/markdown.tmLanguage.json",
        "embeddedLanguages": {
          "meta.embedded.block.frontmatter": "yaml"
        }
      }
    ]
  }
}
```

See the [Syntax Highlight Guide](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-syntax-highlight-guide.md) to learn more about how to register TextMate grammars associated with a language to receive syntax highlighting.

grammars extension point example
