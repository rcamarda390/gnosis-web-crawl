---
title: "Editing JSON with Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/json.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Editing JSON with Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-json-2.md
---

# Editing JSON with Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/json.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Editing JSON with Visual Studio Code.

JSON is a data format that is common in configuration files like package.json or project.json. We also use it extensively in Visual Studio Code for our configuration files. When opening a file that ends with .json, VS Code provides features to make it simpler to write or modify the file's content.

JSON within VS Code

## IntelliSense and validation

For properties and values, both for JSON data with or without a schema, we offer up suggestions as you type with IntelliSense. You can also manually see suggestions with the Trigger Suggestions command (kb(editor.action.triggerSuggest)).

We also perform structural and value verification based on an associated JSON schema giving you red squiggles. To disable validation, use the setting(json.validate.enable) [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

IntelliSense

### Package and project dependencies

We also offer IntelliSense for specific value sets such as package and project dependencies in package.json, project.json, and bower.json.

## Quick navigation

JSON files can get large and we support quick navigation to properties using the Go to Symbol command (kb(workbench.action.gotoSymbol)).

Goto Symbol

## Hovers

When you hover over properties and values for JSON data with or without schema, we will provide additional context.

Hover

## Formatting

You can format your JSON document using kb(editor.action.formatDocument) or Format Document from the context menu.

## Folding

You can fold regions of source code using the folding icons on the gutter between line numbers and line start. Folding regions are available for all object and array elements.

## JSON with Comments

In addition to the default JSON mode following the [JSON specification](https://www.json.org/), VS Code also has a JSON with Comments (jsonc) mode. This mode is used for the VS Code configuration files such as settings.json, tasks.json, or launch.json. When in the JSON with Comments mode, you can use single line (//) as well as block comments (/* */) as used in JavaScript. The mode also accepts trailing commas, but they are discouraged and the editor will display a warning.

The current editor mode is indicated in the editor's Status Bar. Select the mode indicator to change the mode and to configure how file extensions are associated to modes. You can also directly modify the setting(files.associations) [setting](https://code.visualstudio.com/docs/languages/overview.md#add-a-file-extension-to-a-language) to associate file names or file name patterns to jsonc.

## JSON schemas and settings

To understand the structure of JSON files, we use [JSON schemas](https://json-schema.org/). JSON schemas describe the shape of the JSON file, as well as value sets, default values, and descriptions. The JSON support shipped with VS Code supports all draft versions from draft 4 to draft 7, with limited support for drafts 2019-09 and 2020-12.

Servers like [JSON Schema Store](https://www.schemastore.org) provide schemas for most of the common JSON-based configuration files. However, schemas can also be defined in a file in the VS Code workspace, as well as the VS Code settings files.

The association of a JSON file to a schema can be done either in the JSON file itself using the $schema attribute, or in the User or Workspace [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) (File > Preferences > Settings) under the property setting(json.schemas).

VS Code extensions can also define schemas and schema mapping. That's why VS Code already knows about the schema of some well-known JSON files such as package.json, bower.json, and tsconfig.json.

## Mapping in the JSON

In the following example, the JSON file specifies that its contents follow the [CoffeeLint](https://coffeelint.github.io/) schema.

```json
{
   "$schema": "https://json.schemastore.org/coffeelint",
   "line_endings": "unix"
}
```

Note that this syntax is VS Code-specific and not part of the [JSON Schema specification](https://json-schema.org/specification). Adding the $schema key changes the JSON itself, which systems consuming the JSON might not expect, for example, schema validation might fail. If this is the case, you can use one of the other mapping methods.
