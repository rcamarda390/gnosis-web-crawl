---
title: "Markdown and Visual Studio Code: Generating alt text for images"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/markdown.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Markdown and Visual Studio Code: Generating alt text for images."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-markdown.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-markdown-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-markdown-4.md
---

# Markdown and Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/markdown.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Markdown and Visual Studio Code: Generating alt text for images.

## Generating alt text for images

You can use AI to generate or update alt text for images in Markdown files. To generate alt text:

1. Make sure you have [set up Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md) in your VS Code environment. You can get started with Copilot for free.

1. Open a Markdown file.
1. Put the cursor on an image link.
1. Select the Code Action (lightbulb) icon and select Generate alt text.

Screenshot showing a Code Action menu with Generate alt text option for a Markdown image link.

1. If you already have an alt text, select the Code Action, and select Refine alt text.

## Smart selection

Smart selection lets you quickly expand and shrink selection in Markdown documents. This can be used to quickly select entire block elements (such as code blocks or tables) and to select the entire contents of a header section in the Markdown file.

Smart selection uses the following commands:

* Expand: kb(editor.action.smartSelect.expand)
* Shrink: kb(editor.action.smartSelect.shrink)

Selection applies to the following, and follows a traditional hierarchical pattern:

* Headers
* Lists
* Block quotes
* Fenced code blocks
* Html code blocks
* Paragraphs

<video src="images/Markdown/smart-select.mp4" title="Video showing Smart select within a Markdown document expands from a block element, to the block element containing it, to the rest of the content under a header, to the header itself." autoplay loop controls muted></video>

## Link validation

Link validation checks local links in your Markdown code to make sure they are valid. This can catch common mistakes, such linking to a header that was renamed or to a file that no longer exists on disk.

A warning shown in the editor when linking to a file that does not exist

Link validation is off by default. To enable it, set "markdown.validate.enabled": true. VS Code then analyzes Markdown links to headers, images, and other local files. Invalid links are reported as either warnings or errors. All link validation happens locally and there is no checking of external http(s) links.

There are a few settings you can use to customize link validation:

* setting(markdown.validate.fileLinks.enabled) - Enable/disable validation of links to local files: [link](https://code.visualstudio.com/path/to/file.md)
* setting(markdown.validate.fragmentLinks.enabled) - Enable/disable validation of links to headers in the current file: link
* setting(markdown.validate.fileLinks.markdownFragmentLinks) - Enabled/disable validation of links to headers in the other markdown file: [link](https://code.visualstudio.com/docs/languages/other-file.md#some-header)
* setting(markdown.validate.referenceLinks.enabled) - Enable/disable validation of reference links: [link][ref].
* setting(markdown.validate.ignoredLinks) - A list of link globs that skip validation. This is useful if you link to files that don't exist on disk but do exist once the Markdown is published.

## Find All References to headers and links

Use the Find All References (kb(references-view.findReferences)) command to find all locations in the current workspace where a Markdown header or link is referenced:

Jumping to a header in a Markdown file

Find All References is supported for:

* Headers: # My Header. Shows all links to #my-header.
* External links: [text](http://example.com). Shows all links to http://example.com.
* Internal links: [text](https://code.visualstudio.com/docs/languages/path/to/file.md). Shows all links to ./path/to/file.md
* Fragments in links: [text](https://code.visualstudio.com/docs/languages/path/to/file.md#my-header). Shows all links to #my-header in ./path/to/file.md
