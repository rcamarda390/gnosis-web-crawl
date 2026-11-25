---
title: "Use chat in VS Code: Request visual responses"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/chat/chat-overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use chat in VS Code: Request visual responses."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview-4.md
---

# Use chat in VS Code

> Source: https://code.visualstudio.com/docs/chat/chat-overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use chat in VS Code: Request visual responses.

## Request visual responses

In the Agents window, ask for a visual response when a layout, chart, or table makes a result clearer than text alone. Two built-in [skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) support different kinds of output:

* HTML previews: reports, diagrams, comparisons, and static UI mockups. Enable setting(chat.htmlPreview.enabled) and include /html-preview in your request.

* Native visuals (Experimental): metrics, badges, tables, bar charts, and expandable details rendered by VS Code to match your theme, including high contrast themes. Enable setting(chat.nativeComponents.enabled) and include /vscode-ui in your request.

Both settings are off by default. For example:

```prompt
/html-preview compare the two caching approaches in a visual report.
```

```prompt
/vscode-ui compare the full and incremental build times.
```

HTML previews support self-contained HTML and CSS, tables, inline SVG, and expandable sections. They don't support scripts, forms, external links, or external resources. Use them for static documents, not running applications.

Right-click a preview or native visual and select Show Source to inspect its markup. For an HTML preview, select Open Preview for a larger view or Save HTML to export a sanitized, self-contained HTML file. When the corresponding rendering setting is off, visual response blocks appear as source code instead.

## Generate and edit images

feature(image-generation)

Generate illustrations, UI mockups, or other image assets directly in chat. In a [Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) session, the agent uses a dedicated image-generation model, separate from the language model selected for the conversation.

1. Verify that setting(chat.copilot.imageGeneration.model) is set to an image-generation model.

1. Ask the agent to generate an image. Describe the subject, style, and intended use. For example:

    ```prompt
    Generate a wide mountain landscape illustration for my app's welcome screen. Use muted colors and leave space for a heading on the left.
    ```

1. Review the result and send a follow-up request to edit it:

    ```prompt
    Make it nighttime and add a few stars, keeping the space for the heading.
    ```

1. Select Save next to the image in chat to download it to your device.

To edit an existing image, [attach the image as context](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md) and describe the changes. You can also ask for multiple images, such as three variations of an illustration with different color palettes.

Image generation requires access to the image model and follows [tool permission controls](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md). Prompts and selected reference images are sent to the image model. Generation and editing use [AI credits](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md) in addition to those used by the conversation model. Check the model setting for current rates, and expand an image-generation tool call to review its AI-credit usage, duration, and input and output usage.

## Generate and edit images (cont. 1)

To request a visible 'Made with AI' label on generated or edited images, turn on setting(chat.copilot.imageGeneration.watermark). This setting defaults to false and applies to new and existing Copilot sessions without turning image generation on. The image model generates the label, so it isn't guaranteed. Turning the setting off doesn't remove existing labels from reference images.

To turn off image generation, set setting(chat.copilot.imageGeneration.model) to Off. This prevents future image-generation tool calls, but doesn't prevent the agent from creating SVGs or other graphics by writing code.
