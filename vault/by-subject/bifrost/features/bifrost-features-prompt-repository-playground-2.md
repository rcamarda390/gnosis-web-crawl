---
title: "Playground: Getting Started"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/prompt-repository/playground.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Playground: Getting Started."
relates_to: ["bifrost-features-prompt-repository-playground", "bifrost-features-prompt-repository-playground-3"]
---

# Playground

> Source: https://docs.getbifrost.ai/features/prompt-repository/playground.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Playground: Getting Started.

## Getting Started

<Steps>
  <Step title="Create a folder (optional)">
    Click the **"+"** button in the sidebar and select **New Folder**.

    Folders help organize prompts by team, feature, or use case.

    <img src="https://mintcdn.com/bifrost/ET7tkxwvCxHtOs15/media/prompt-repo-create-folder.png?fit=max&auto=format&n=ET7tkxwvCxHtOs15&q=85&s=0603837152803e14f1b5bf8f88dfd07c" alt="Create Folder" width="3024" height="1718" data-path="media/prompt-repo-create-folder.png" />
  </Step>

  <Step title="Create a prompt">
    Click **"+"** again and choose **New Prompt**.\
    Give it a name and optionally assign it to a folder.

    <img src="https://mintcdn.com/bifrost/ET7tkxwvCxHtOs15/media/prompt-repo-create-prompt.png?fit=max&auto=format&n=ET7tkxwvCxHtOs15&q=85&s=f70c827221e3db7f4db4554632505222" alt="Create Prompt" width="3024" height="1718" data-path="media/prompt-repo-create-prompt.png" />
  </Step>

  <Step title="Build your prompt">
    Add messages to your prompt in the Playground:

    * **System messages** for instructions
    * **User messages** for input
    * **Assistant messages** for examples or few-shot responses

    Configure the provider, model, and parameters from the settings panel on the right.

    <img src="https://mintcdn.com/bifrost/ET7tkxwvCxHtOs15/media/prompt-repo-playground.png?fit=max&auto=format&n=ET7tkxwvCxHtOs15&q=85&s=a9612dfff7694da331459866cc89792c" alt="Playground" width="3024" height="1718" data-path="media/prompt-repo-playground.png" />
  </Step>

  <Step title="Run the prompt">
    Click **Run** or press `Cmd + S` / `Ctrl + S`.

    Optionally, if you do not want to execute the prompt and only want to add a message to history, use the **+ Add** button.
  </Step>

  <Step title="Save and publish a version">
    Once you're satisfied with the results:

    1. **Save Session** to preserve your work
    2. **Commit Version** to create an immutable snapshot

## Getting Started (cont. 1)

           <img src="https://mintcdn.com/bifrost/ET7tkxwvCxHtOs15/media/prompt-repo-commit.png?fit=max&auto=format&n=ET7tkxwvCxHtOs15&q=85&s=6dcc7372880d01329ce2526cc17c1656" alt="Commit Version" width="3024" height="1718" data-path="media/prompt-repo-commit.png" />
  </Step>
</Steps>

## Key Capabilities

### Version Control

Each committed version creates a permanent record of your prompt.

This allows teams to track changes and safely iterate without breaking production prompts.

Key characteristics:

* **Sequential versioning** - v1, v2, v3, ...
* **Commit messages** explaining what changed
* **Immutable history**

### Multi-Provider Testing

You can switch between providers and models directly in the Playground.

Supported providers may include:

* OpenAI
* Anthropic
* AWS Bedrock
* Others configured in your Bifrost instance

You can also choose which API key to use:

* **Auto**: Uses the first available key.
* **Specific key**: Select a particular key.
* **Virtual key**: Uses governance-managed keys.

This makes it easy to compare how different models respond to the same prompt.

### Message Types

The Playground supports several message roles:

* **System**: Defines behavior or instructions.
* **User**: Input to the model.
* **Assistant**: The model's response to the user's input.
* **Tool Calls**: Function calls made by the model.
* **Tool Results**: Mock or real responses from called tools.

These allow you to simulate complex conversations and agent workflows.

### Attachments

For models that support multimodal input, you can attach files directly to user messages.

Supported attachments may include:

* Images
* PDFs
* Other supported file types

Attachments are only enabled when the selected model supports them.

### Drag-and-Drop Organization

Prompts can be reorganized easily using drag and drop in the sidebar.

You can move prompts:

* Between folders
* Back to the root level
