---
title: "Markdown and Visual Studio Code: Creating links to a header in another file"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/markdown.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Markdown and Visual Studio Code: Creating links to a header in another file."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-markdown.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-markdown-3.md
---

# Markdown and Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/markdown.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Markdown and Visual Studio Code: Creating links to a header in another file.

## Creating links to a header in another file

Need to link to a header in another Markdown document but don't remember or want to type out the full file path? Try using workspace header completions! To start, just type ## in a Markdown link to see a list of all Markdown headers from the current workspace:

Suggestions for all Markdown headers in the current workspace

Accept one of these completions to insert the full link to that header, even if it's in another file:

Adding a link to the selected header in another file

You can configure if/when workspace header completions show with the setting(markdown.suggest.paths.includeWorkspaceHeaderCompletions) setting. Valid setting values are:

* onDoubleHash (the default)—Show workspace header completions only after you type ##.
* onSingleOrDoubleHash—Show workspace header completions after you type # or ##.
* never—Never show workspace header completions.

Keep in mind that finding all headers in the current workspace can be expensive, so there might be a slight delay the first time they are requested, especially for workspaces with lots of Markdown files.

## Inserting images and links to files

In addition to path completion, VS Code also supports a few other ways to insert images and file links into your Markdown documents:

You can Drag and drop a file from VS Code's Explorer or from your operating system into a Markdown editor. Start by dragging a file from VS Code's Explorer over your Markdown code and then hold down kbstyle(Shift) to start dropping it into the file. The preview cursor shows where it will be inserted when you drop it.

<video src="images/Markdown/drop-link.mp4" title="Video showing Inserting a Markdown link by dragging and dropping from the explorer." autoplay loop controls muted></video>

If you prefer using the keyboard, you can also Copy and paste a file or image data into a Markdown editor. When you paste a file, a link to a file, or a URL, you can choose to insert a Markdown link or to include the link as plain text.

Inserting a Markdown link by pasting a link in the editor

Or you can use the  Markdown: Insert Image from Workspace command to insert images and  Markdown: Insert Link to File in Workspace to insert file links.

Inserted images use Markdown image syntax . Links insert a normal Markdown link [](https://code.visualstudio.com/docs/languages/path/to/file.md)`.

By default VS Code automatically copies dropped or pasted images outside of the workspace into your workspace. The setting(markdown.copyFiles.destination) setting controls where the new image file should be created. This setting maps [globs](https://code.visualstudio.com/docs/editor/glob-patterns.md) that match on the current Markdown document to image destinations. The image destinations can also use some simple variables. See the setting(markdown.copyFiles.destination) setting description for information about the available variables.

For example, if you want every Markdown file under /docs in your workspace to put new media files into an images directory specific to the current file, you can write:

```jsonc
"markdown.copyFiles.destination": {
  "/docs/**/*": "images/${documentBaseName}/"
}
```

## Inserting images and links to files (cont. 1)

Now when a new file is pasted in /docs/api/readme.md, the image file is created at /docs/api/images/readme/image.png.

You can even use simple regular expressions to transform variables in a [similar way to snippets](by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets.md). For example, this transform uses only the first letter of the document file name when creating the media file:

```jsonc
"markdown.copyFiles.destination": {
  "/docs/**/*": "images/${documentBaseName/(.).*/$1/}/"
}
```

When a new file is pasted into /docs/api/readme.md, the image is now created under /docs/api/images/r/image.png.
