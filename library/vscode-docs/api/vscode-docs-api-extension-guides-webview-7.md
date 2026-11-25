---
title: "Webview API: Theming webview content"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/webview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Webview API: Theming webview content."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview-6.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview-8.md
---

# Webview API

> Source: https://code.visualstudio.com/api/extension-guides/webview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webview API: Theming webview content.

## Theming webview content

Webview can use CSS to change their appearance based on VS Code's current theme. VS Code groups themes into three categories, and adds a special class to the body element to indicate the current theme:

- vscode-light - Light themes.
- vscode-dark - Dark themes.
- vscode-high-contrast - High contrast themes.

The following CSS changes the text color of the webview based on the user's current theme:

```css
body.vscode-light {
  color: black;
}

body.vscode-dark {
  color: white;
}

body.vscode-high-contrast {
  color: red;
}
```

When developing a webview application, make sure that it works for the three types of themes. And always test your webview in high-contrast mode to make sure it will be usable by people with visual disabilities.

Webviews can also access VS Code theme colors using [CSS variables](https://developer.mozilla.org/docs/Web/CSS/Using_CSS_variables). These variable names are prefixed with vscode and replace the . with -. For example editor.foreground becomes var(--vscode-editor-foreground):

```css
code {
  color: var(--vscode-editor-foreground);
}
```

Review the [Theme Color Reference](by-subject/vscode-docs/api/vscode-docs-api-references-theme-color.md) for the available theme variables. [An extension](https://marketplace.visualstudio.com/items?itemName=connor4312.css-theme-completions) is available which provides IntelliSense suggestions for the variables.

The following font related variables are also defined:

- --vscode-editor-font-family - Editor font family (from the editor.fontFamily setting).
- --vscode-editor-font-weight - Editor font weight (from the editor.fontWeight setting).
- --vscode-editor-font-size - Editor font size (from the editor.fontSize setting).

Finally, for special cases where you need to write CSS that targets a single theme, the body element of webviews has a data attribute called vscode-theme-id that stores the ID of the currently active theme. This lets you write theme-specific CSS for webviews:

## Theming webview content (cont. 1)

```css
body[data-vscode-theme-id="One Dark Pro"] {
    background: hotpink;
}
```

## Supported media formats

Webviews support audio and video, however not every media codec or media file container type is supported.

The following audio formats can be used in Webviews:

- Wav
- Mp3
- Ogg
- Flac

The following video formats can be used in webviews:

- H.264
- VP8

For video files, make sure that both the video and audio track's media formats are supported. Many .mp4 files for example use H.264 for video and AAC audio. VS Code will be able to play the video part of the mp4, but since AAC audio is not supported there won't be any sound. Instead you need to use mp3 for the audio track.

## Editor title actions

To add a command to a webview panel's editor title, contribute it to editor/title and use activeWebviewPanelId to match the panel's view type. The view type is the first argument passed to [window.createWebviewPanel](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md):

```json
"contributes": {
  "menus": {
    "editor/title": [
      {
        "command": "catCoding.doRefactor",
        "when": "activeWebviewPanelId == 'catCoding'",
        "group": "navigation"
      }
    ]
  },
  "commands": [
    {
      "command": "catCoding.doRefactor",
      "title": "Refactor",
      "category": "Cat Coding"
    }
  ]
}
```
