---
title: "Contribution Points: Configuration property schema (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/contribution-points.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Contribution Points: Configuration property schema (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-6.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-8.md
---

# Contribution Points

> Source: https://code.visualstudio.com/api/references/contribution-points.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Contribution Points: Configuration property schema (cont. 2).

## Configuration property schema (cont. 2)

You can also provide an enumDescriptions property, an array of strings of the same length as the enum property. The enumDescriptions property provides a description in the settings UI at the bottom of the dropdown menu corresponding to each enum item. \
You can also use markdownEnumDescriptions instead of enumDescriptions, and your descriptions will be parsed as Markdown. markdownEnumDescriptions takes precedence over enumDescriptions. \
To customize the dropdown option names in the settings UI, you can use enumItemLabels.

Example:

```json
{
  "settingsEditorTestExtension.enumSetting": {
    "type": "string",
    "enum": ["first", "second", "third"],
    "markdownEnumDescriptions": ["The *first* enum", "The *second* enum", "The *third* enum"],
    "enumItemLabels": ["1st", "2nd", "3rd"],
    "default": "first",
    "description": "Example setting with an enum"
  }
}
```

settings UI screenshot of example enum setting above

#### deprecationMessage / markdownDeprecationMessage

If you set deprecationMessage, or markdownDeprecationMessage, the setting will get a warning underline with your specified message. Also, the setting will be hidden from the settings UI unless it is configured by the user. If you set markdownDeprecationMessage, the markdown will not be rendered in the setting hover or the problems view. If you set both properties, deprecationMessage will be shown in the hover and the problems view, and markdownDeprecationMessage will be rendered as Markdown in the settings UI.

Example:

```json
{
  "json.colorDecorators.enable": {
    "type": "boolean",
    "description": "Enables or disables color decorators",
    "markdownDeprecationMessage": "**Deprecated**: Please use `#editor.colorDecorators#` instead.",
    "deprecationMessage": "Deprecated: Please use editor.colorDecorators instead."
  }
}
```

#### Other JSON Schema properties

You can use any of the validation JSON Schema properties to describe other constraints on configuration values:

## Configuration property schema (cont. 3)

- default for defining the default value of a property
- minimum and maximum for restricting numeric values
- maxLength, minLength for restricting string length
- pattern for restricting strings to a given regular expression
- patternErrorMessage for giving a tailored error message when a pattern does not match.
- format for restricting strings to well-known formats, such as date, time, ipv4, email,
  and uri
- maxItems, minItems for restricting array length
- editPresentation for controlling whether a single-line inputbox or multi-line textarea is rendered for the string setting in the Settings editor

#### Unsupported JSON Schema properties

Not supported in the configuration section are:

- $ref and definition: The configuration schemas need to be self-contained and cannot make assumptions about what the aggregated settings JSON schema document looks like.

For more details on these and other features, see the [JSON Schema Reference](https://json-schema.org/overview/what-is-jsonschema).

#### scope

Configuration scopes determine when a setting is available to the user through the Settings editor and whether the setting is applicable. If no scope is declared, the default is window.

A configuration setting can have one of the following possible scopes:
