---
title: "Markdown Extension: Resolve editors from the extension host (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/markdown-extension.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Markdown Extension: Resolve editors from the extension host (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-markdown-extension.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-markdown-extension-3.md
---

# Markdown Extension

> Source: https://code.visualstudio.com/api/extension-guides/markdown-extension.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Markdown Extension: Resolve editors from the extension host (cont. 1).

## Resolve editors from the extension host (cont. 1)

```ts
import * as vscode from 'vscode';

interface ResolveRequest {
  readonly providerId: string;
  readonly language: string;
  readonly documentUri: vscode.Uri;
}

interface HostTransport {
  readonly runtimeKey: string;
  readonly onDidReceiveMessage: vscode.Event<unknown>;
  readonly onDidDispose: vscode.Event<void>;
  sendMessage(message: unknown): void;
}

const providerId = 'taskProgress';

export function activate(context: vscode.ExtensionContext) {
  const provider = {
    resolve(_request: ResolveRequest, _token: vscode.CancellationToken) {
      return {
        content: {
          uri: vscode.Uri.joinPath(context.extensionUri, 'editor', 'index.html')
        },
        runtimeKey: 'task-progress-v1',
        contentType: 'text' as const,
        initialHeight: 80
      };
    },

    createHostTransport(
      transport: HostTransport,
      token: vscode.CancellationToken
    ) {
      if (token.isCancellationRequested) {
        return;
      }

      return transport.onDidReceiveMessage(message => {
        if (isReadyMessage(message)) {
          transport.sendMessage({ type: 'hostReady' });
        }
      });
    }
  };

  return {
    markdownCodeBlockEditors: {
      apiV2: {
        getProvider(id: string) {
          return id === providerId ? provider : undefined;
        }
      }
    }
  };
}

function isReadyMessage(message: unknown): message is { type: 'ready' } {
  return typeof message === 'object'
    && message !== null
    && 'type' in message
    && message.type === 'ready';
}
```

The resolve method receives the provider ID, full fenced code block info string, and Markdown document URI. It can return HTML directly with content.html and an optional content.baseUri, or return an HTML file with content.uri. Returned resources must be within the extension or workspace.

## Resolve editors from the extension host (cont. 2)

The resolved editor can also override runtimeKey, contentType, initialHeight, and sandbox. A returned runtimeKey must also contain 1 to 256 characters. A returned sandbox permission is granted only when the contribution also permits it.

API version 2 providers can implement createHostTransport for bidirectional notifications between the extension host and an iframe runtime. In the iframe, use the optional WebEditorClient.hostTransport:

```ts
const transport = client.hostTransport;
if (transport) {
  transport.onMessage(message => {
    console.log('Message from the extension host', message);
  });
  transport.sendMessage({ type: 'ready' });
}
```

The host buffers messages while createHostTransport initializes. Return a vscode.Disposable to clean up listeners and resources when the iframe runtime is disposed. Use transport.onDidDispose when the extension must react immediately to runtime disposal.

## Reuse iframe runtimes

The Markdown editor virtualizes and pools physical iframes. Editors with the same runtimeKey can reuse an iframe runtime as code blocks enter and leave the viewport. Use the same key only when the editors have compatible HTML, scripts, and runtime behavior.

For a static provider, the default runtime key combines the provider ID and extension version. For an exported provider, the resolved runtimeKey takes precedence over the contribution value. If neither is present, the Markdown editor derives a key from the provider, extension version, and language.

Runtime reuse preserves the iframe application and host transport, but the web editor protocol updates the code block content and read-only state for each logical editor. Do not store code block-specific state outside the synchronized content unless you reset that state when the content changes.
