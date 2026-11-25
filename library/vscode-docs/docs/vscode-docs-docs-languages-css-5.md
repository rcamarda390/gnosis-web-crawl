---
title: "CSS, SCSS and Less: Customizing CSS, SCSS and Less Settings (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/css.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use CSS, SCSS and Less: Customizing CSS, SCSS and Less Settings (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-css.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-css-4.md
---

# CSS, SCSS and Less

> Source: https://code.visualstudio.com/docs/languages/css.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CSS, SCSS and Less: Customizing CSS, SCSS and Less Settings (cont. 2).

## Customizing CSS, SCSS and Less Settings (cont. 2)

important | Warn when using !important as it is an indication that the specificity of the entire CSS has gotten out of control and needs to be refactored. | ignore
float | Warn when using float as floats lead to fragile CSS that is easy to break if one aspect of the layout changes. | ignore
idSelector | Warn when using selectors for an id #id as selectors should not contain IDs because these rules are too tightly coupled with the HTML. | ignore

## Next steps

Read on to find out about:

* [Configure Tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md) - Dig into Tasks to help you transpile your SCSS and Less to CSS.
* [Basic Editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) - Learn about the powerful VS Code editor.
* [Code Navigation](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) - Move quickly through your source code.
* [HTML](by-subject/vscode-docs/docs/vscode-docs-docs-languages-html.md) - CSS is just the start, HTML is also very well supported in VS Code.

## Common questions

### Does VS Code provide a color picker?

Yes, hover over a CSS color reference and the color picker is displayed.

### Is there support for the indentation based Sass syntax (.sass)?

No, but there are several extensions in the Marketplace supporting the indented flavor of Sass, for example, the [Sass](https://marketplace.visualstudio.com/items?itemName=Syler.sass-indented) extension originally created by Robin Bentley, now maintained by Leonard Grosoli.
