---
title: "IntelliSense"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/intellisense.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use IntelliSense."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense-2.md
---

# IntelliSense

> Source: https://code.visualstudio.com/docs/editing/intellisense.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IntelliSense.

IntelliSense is a general term for various code editing features including: code completion, parameter info, quick info, and member lists. IntelliSense features are sometimes called by other names such as "code completion", "content assist", and "code hinting."

<video src="images/intellisense/intellisense.mp4" title="Video that shows IntelliSense in action. When typing 'app' for an Express app, suggestions are shown, such as '_router'." autoplay loop controls muted></video>

## IntelliSense for your programming language

Visual Studio Code IntelliSense is provided for JavaScript, TypeScript, JSON, HTML, CSS, SCSS, and Less out of the box. VS Code supports word-based completions for any programming language but can also be configured to have richer IntelliSense by installing a language extension.

Below are the most popular language extensions in the [Visual Studio Marketplace](https://marketplace.visualstudio.com/vscode). Select an extension tile below to read the description and reviews to decide which extension is best for you.

<div class="marketplace-extensions-languages-curated"></div>

## IntelliSense features

VS Code IntelliSense features are powered by a language service. A language service provides intelligent code completions based on language semantics and an analysis of your source code. If a language service knows possible completions, the IntelliSense suggestions will pop up as you type. If you continue typing characters, the list of members (variables, methods, and more) is filtered to only include members containing your typed characters. Pressing kbstyle(Tab) or kbstyle(Enter) will insert the selected member.

You can trigger IntelliSense in any editor window by typing kb(editor.action.triggerSuggest) or by typing a trigger character (such as the dot character (kbstyle(.)) in JavaScript).

<video src="images/intellisense/intellisense_packagejson.mp4" title="Video that shows IntelliSense triggered with 'Ctrl+Space' in a 'package.json' file." autoplay loop controls muted></video>

> [!TIP]
> The suggestions control supports CamelCase filtering, which means that you can type the uppercase letters in a method name to limit the suggestions. For example, "cra" brings up "createApplication".

If you prefer, you can turn off IntelliSense while you type. See Customizing IntelliSense, to learn how to disable or customize VS Code's IntelliSense features.

As provided by the language service, you can see quick info for each method by either pressing kb(toggleSuggestionDetails) or selecting the > icon. The accompanying documentation for the method expands to the side. The expanded documentation remains available and updates as you navigate the list. You can close this by pressing kb(toggleSuggestionDetails) again or by selecting the close icon.

<video src="images/intellisense/intellisense_docs.mp4" title="Video that shows quick info for suggestions." autoplay loop controls muted></video>

After choosing a method, you are provided with parameter info.

parameter info

## IntelliSense features (cont. 1)

When applicable, a language service surfaces the underlying types in the quick info and method signatures. In the previous screenshot, you can see several any types. Because JavaScript is dynamic and doesn't need or enforce types, any suggests that the variable can be of any type.

## Types of completions

The JavaScript code in the following screenshot illustrates IntelliSense completions. IntelliSense gives both inferred proposals and the global identifiers of the project. The inferred symbols are presented first, followed by the global identifiers (indicated by the abc word icon).

intellisense icons

VS Code IntelliSense offers different types of completions, including language server suggestions, snippets, and simple word-based textual completions.
