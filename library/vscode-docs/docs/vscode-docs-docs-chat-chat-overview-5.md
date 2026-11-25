---
title: "Use chat in VS Code: Personalize chat"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/chat/chat-overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use chat in VS Code: Personalize chat."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview-6.md
---

# Use chat in VS Code

> Source: https://code.visualstudio.com/docs/chat/chat-overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use chat in VS Code: Personalize chat.

## Personalize chat

Adjust how chat content appears, add an interactive pet, or set a decorative background in the Agents window.

## Customize the chat display

Use these settings to adjust the chat transcript:

| Display option | Settings |
|----------------|----------|
| Markdown font | Set the font family with setting(chat.fontFamily) and the font size with setting(chat.fontSize). |
| Code block font and layout | Set the font family, size, weight, and line height with setting(chat.editor.fontFamily), setting(chat.editor.fontSize), setting(chat.editor.fontWeight), and setting(chat.editor.lineHeight). Control line wrapping with setting(chat.editor.wordWrap). |
| Sticky prompts | Use setting(chat.stickyScroll.enabled) to pin the current prompt to the top of the transcript while you scroll. |
| Request timestamps | Use setting(chat.verbose) to show or hide request and completion timestamps. Hover over a completion timestamp to view the elapsed response time. |
| Persistent progress (Experimental) | Use setting(chat.persistentProgress) to keep a progress indicator visible until an agent response finishes. Choose a colored or monochrome Draw animation, or turn the indicator off. |

To adjust reasoning and tool-call details, select More Actions > View Mode in the Chat view, or use setting(chat.persistentProgressVerbosity) (Experimental). Compact (default) previews tool calls as they run and collapses completed groups, Verbose keeps tool calls expanded, and Conversation groups reasoning and tool calls into collapsed sections.

Persistent progress defaults to Draw. The verbosity setting has no effect when persistent progress is Off.

For more chat preferences, see the [AI settings reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md).

## Customize the Agents window chat background

feature(agents-window-chat-backgrounds)

Add a decorative background to the chat area of the Agents window without changing chat in the main VS Code window.

To set a background, run the Chat: Set Background... command from the Command Palette (kb(workbench.action.showCommands)) or right-click an empty area of the chat. Then, choose one of these options:

* No Background: remove the background for the current color theme.
* Codicons: use a theme-aware pattern of built-in VS Code icons.
* Image...: select an image from your machine.
* Recently used: reuse one of your five most recent background images.

For an image background, run Chat: Change Background Layout... to repeat, stretch, center, or position the image along an edge or in a corner for the current color theme. Moving through the layout options previews each one. Select an option to save it, or dismiss the picker to restore the previous layout.

> [!NOTE]
> Light and dark color themes have separate backgrounds and image layouts. These choices are stored on the current machine and don't sync across devices.

Backgrounds are hidden in high contrast themes to preserve chat readability. The background commands are also unavailable while a high contrast theme is active.

#### Generate a chat background

feature(image-generation)

Generate a background from a text description instead of finding an image yourself. Configure image generation and keep setting(chat.agentSessions.appearanceTools.enabled) turned on.

In a [Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) session in the Agents window, ask the agent to generate an image and apply it as your chat background. For example:

```prompt
Generate a subtle mountain landscape and set it as my chat background.
```

If you don't specify colors, the agent uses your current theme as guidance and aims to keep chat messages readable. Explicit colors and design preferences in your prompt take precedence over the theme.

## Customize the Agents window chat background (cont. 1)

> [!NOTE]
> Image generation requires access to the selected model and uses [AI credits](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md) in addition to those used by the conversation model. This workflow isn't available in the browser version of the Agents window.
