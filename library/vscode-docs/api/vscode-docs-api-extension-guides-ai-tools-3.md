---
title: "Language Model Tool API: 2. Tool implementation"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/tools.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Language Model Tool API: 2. Tool implementation."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-tools.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-tools-2.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-tools-4.md
---

# Language Model Tool API

> Source: https://code.visualstudio.com/api/extension-guides/ai/tools.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Language Model Tool API: 2. Tool implementation.

## 2. Tool implementation

Implement the language model tool by using the [Language Model API](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md). This consists of the following steps:

1. On activation of the extension, register the tool with [vscode.lm.registerTool](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md).

    Provide the name of the tool as you specified it in the name property in package.json.

    If you want the tool to be private to your extension, skip the tool registration step.

    ```ts
    export function registerChatTools(context: vscode.ExtensionContext) {
        context.subscriptions.push(vscode.lm.registerTool('chat-tools-sample_tabCount', new TabCountTool()));
    }
    ```

1. Create a class that implements the [vscode.LanguageModelTool<>](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) interface.

1. Add tool confirmation messages in the prepareInvocation method.

    A generic confirmation dialog will always be shown for tools from extensions, but the tool can customize the confirmation message. Give enough context to the user to understand what the tool is doing. The message can be a MarkdownString containing a code block.

    The following example shows how to provide a confirmation message for the tab count tool.

    ```ts
    async prepareInvocation(
        options: vscode.LanguageModelToolInvocationPrepareOptions<ITabCountParameters>,
        _token: vscode.CancellationToken
    ) {
        const confirmationMessages = {
            title: 'Count the number of open tabs',
            message: new vscode.MarkdownString(
                `Count the number of open tabs?` +
                (options.input.tabGroup !== undefined
                    ? ` in tab group ${options.input.tabGroup}`
                    : '')
            ),
        };

        return {
            invocationMessage: 'Counting the number of tabs',
            confirmationMessages,
        };
    }
    ```

## 2. Tool implementation (cont. 1)

    If prepareInvocation returned undefined, the generic confirmation message will be shown. Note that the user can also select to "Always Allow" a certain tool.

1. Define an interface that describes the tool input parameters.

    The interface is used in the invoke method of the vscode.LanguageModelTool class. The input parameters are validated against the JSON schema you defined in the inputSchema in package.json.

    The following example shows the interface for the tab count tool.

    ```ts
    export interface ITabCountParameters {
        tabGroup?: number;
    }
    ```

1. Implement the invoke method. This method is called when the language model tool is invoked while processing a chat prompt.

    The invoke method receives the tool input parameters in the options parameter. The parameters are validated against the JSON schema defined in inputSchema in package.json.

    When an error occurs, throw an error with a message that makes sense to the LLM. Optionally, provide instructions on what the LLM should do next, such as retrying with different parameters, or performing a different action.

    The following example shows the implementation of the tab count tool. The result of the tool is an instance of type vscode.LanguageModelToolResult.
