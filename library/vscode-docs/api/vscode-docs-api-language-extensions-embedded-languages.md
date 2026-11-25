---
title: "Embedded Programming Languages"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/language-extensions/embedded-languages.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Embedded Programming Languages."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-embedded-languages-2.md
---

# Embedded Programming Languages

> Source: https://code.visualstudio.com/api/language-extensions/embedded-languages.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Embedded Programming Languages.

Visual Studio Code provides rich language features for programming languages. As you have read in the
[Language Server extension guide](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-language-server-extension-guide.md), you can write language servers to support any programming language. However, it involves more effort to enable such support for embedded languages.

Today, there are an increasing number of embedded languages, such as:

- JavaScript and CSS in HTML
- JSX in JavaScript
- Interpolation in templating languages, for example Vue, Handlebars and Razor
- HTML in PHP

This guide focuses on implementing language features for embedded languages. If you are interested in providing syntax highlighting for embedded languages, you can find information in the [Syntax Highlight guide](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-syntax-highlight-guide.md).

This guide includes two samples that illustrate two approaches to build such a language server: Language Services and Request Forwarding. We'll review both samples and conclude with each approach's pros and cons.

Source code for both samples can be found at:

- [Language Server for Embedded Language with Language Services](https://github.com/microsoft/vscode-extension-samples/tree/main/lsp-embedded-language-service)
- [Language Server for Embedded Language with Request Forwarding](https://github.com/microsoft/vscode-extension-samples/tree/main/lsp-embedded-request-forwarding)

Here's the embedded language server we'll be building:

sample

Both samples contribute a new language, html1, for illustration purpose. You can create a file .html1 and test the following functionalities:

- Completions for HTML tags
- Completions for CSS in <style> tag
- Diagnostics for CSS (only in the Language Services sample)

## Language Services

A language service is a library that implements [programmatic language features](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-programmatic-language-features.md) for a single language. A language server can embed language services to handle embedded languages.

Here's an outline of VS Code's HTML support:

- The built-in [html extension](https://github.com/microsoft/vscode/tree/main/extensions/html) only provides syntax highlighting and language configuration for HTML.
- The built-in [html-language-features extension](https://github.com/microsoft/vscode/tree/main/extensions/html-language-features) includes an HTML Language Server to offer programmatic language features for HTML.
- The HTML Language Server uses [vscode-html-languageservice](https://github.com/microsoft/vscode-html-languageservice) to support HTML.
- The CSS Language Server uses [vscode-css-languageservice](https://github.com/microsoft/vscode-css-languageservice) to support CSS in HTML.

The HTML language server analyzes an HTML document, breaks it down into language regions, and uses the corresponding language service to handle language server requests.

For example:

- For auto-completion request at <|, the HTML language server uses the HTML language service to provide HTML completions.
- For auto-completion request at <style>.foo { | }</style>, the HTML language server uses the CSS language service to provide CSS completions.

Let's examine the [lsp-embedded-language-service](https://github.com/microsoft/vscode-extension-samples/tree/main/lsp-embedded-language-service) sample, a simplified version of the HTML language server that implements auto-completion for HTML and CSS, and diagnostic errors for CSS.
