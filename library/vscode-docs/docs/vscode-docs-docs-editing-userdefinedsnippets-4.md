---
title: "Snippets in Visual Studio Code: Variables (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/userdefinedsnippets.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Snippets in Visual Studio Code: Variables (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets-5.md
---

# Snippets in Visual Studio Code

> Source: https://code.visualstudio.com/docs/editing/userdefinedsnippets.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Snippets in Visual Studio Code: Variables (cont. 1).

## Variables (cont. 1)

* CURRENT_YEAR The current year
* CURRENT_YEAR_SHORT The current year's last two digits
* CURRENT_MONTH The month as two digits (example '02')
* CURRENT_MONTH_NAME The full name of the month (example 'July')
* CURRENT_MONTH_NAME_SHORT The short name of the month (example 'Jul')
* CURRENT_DATE The day of the month as two digits (example '08')
* CURRENT_DAY_NAME The name of day (example 'Monday')
* CURRENT_DAY_NAME_SHORT The short name of the day (example 'Mon')
* CURRENT_HOUR The current hour in 24-hour clock format
* CURRENT_MINUTE The current minute as two digits
* CURRENT_SECOND The current second as two digits
* CURRENT_MILLISECOND The current millisecond as three digits (example 078)
* CURRENT_SECONDS_UNIX The number of seconds since the Unix epoch
* CURRENT_MILLISECONDS_UNIX The number of milliseconds since the Unix epoch
* CURRENT_TIMEZONE_OFFSET The current UTC time zone offset as +HH:MM or -HH:MM (example -07:00).
* CURRENT_TIMEZONE_NAME The IANA name of the current time zone (example America/Los_Angeles)

For inserting random values:

* RANDOM 6 random Base-10 digits
* RANDOM_HEX 6 random Base-16 digits
* UUID A Version 4 UUID

For inserting line or block comments, honoring the current language:

* BLOCK_COMMENT_START Example output: in PHP /* or in HTML <!--
* BLOCK_COMMENT_END Example output: in PHP */ or in HTML -->
* LINE_COMMENT Example output: in PHP //

The snippet below inserts /* Hello World */ in JavaScript files and <!-- Hello World --> in HTML files:

```json
{
    "hello": {
        "scope": "javascript,html",
        "prefix": "hello",
        "body": "$BLOCK_COMMENT_START Hello World $BLOCK_COMMENT_END"
    }
}
```

## Variable transforms

Transformations allow you to modify the value of a variable before it is inserted. The definition of a transformation consists of three parts:

1. A regular expression that is matched against the value of a variable, or the empty string when the variable cannot be resolved.
2. A "format string" that allows you to reference matching groups from the regular expression. The format string allows for conditional inserts and simple modifications.
3. Options that are passed to the regular expression.

The following example inserts the name of the current file without its ending, so from foo.txt it makes foo.

```
${TM_FILENAME/(.*)\\..+$/$1/}
  |           |         |  |
  |           |         |  |-> no options
  |           |         |
  |           |         |-> references the contents of the first
  |           |             capture group
  |           |
  |           |-> regex to capture everything before
  |               the final `.suffix`
  |
  |-> resolves to the filename
```

## Placeholder-Transform

Like a Variable-Transform, a transformation of a placeholder allows changing the inserted text for the placeholder when moving to the next tab stop.
The inserted text is matched with the regular expression and the match or matches - depending on the options - are replaced with the specified replacement format text.
Every occurrence of a placeholder can define its own transformation independently using the value of the first placeholder.
The format for Placeholder-Transforms is the same as for Variable-Transforms.

## Transform examples

The examples are shown within double quotes, as they would appear inside a snippet body, to illustrate the need to double escape certain characters. Sample transformations and the resulting output for the filename example-123.456-TEST.js.

Example | Output | Explanation
-------------|--------|------------
"${TM_FILENAME/[\\.]/_/}" | example-123_456-TEST.js | Replace the first . with _
"${TM_FILENAME/[\\.-]/_/g}" | example_123_456_TEST_js | Replace each . or - with _
"${TM_FILENAME/(.*)/${1:/upcase}/}" | EXAMPLE-123.456-TEST.JS | Change to all uppercase
"${TM_FILENAME/[^0-9a-z]//gi}" | example123456TESTjs | Remove non-alphanumeric characters
