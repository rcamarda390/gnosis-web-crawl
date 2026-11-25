---
title: "Embedded Programming Languages: Request Forwarding"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/language-extensions/embedded-languages.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Embedded Programming Languages: Request Forwarding."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-embedded-languages.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-embedded-languages-2.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-embedded-languages-4.md
---

# Embedded Programming Languages

> Source: https://code.visualstudio.com/api/language-extensions/embedded-languages.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Embedded Programming Languages: Request Forwarding.

## Request Forwarding

In a nutshell, request forwarding works in a similar way as language services. The request forwarding approach also takes language server requests, computes virtual content, and calculates the responses.

The major differences are:

- While the language service approach uses libraries to calculate language server responses, request forwarding sends the request back to VS Code to use extensions that are active and have registered a completion provider for the embedded language.

Here is the simple example again:

```html
<div></div>
<style>.foo { | }</style>
```

Autocompletion happens in this way:

- The language client registers a virtual text document provider for embedded-content document using workspace.registerTextDocumentContentProvider.
- The language client hijacks completion requests for <FILE_URI>.
- The language client determines that the request position falls into a CSS region.
- The language client constructs a new URI, such as embedded-content://css/<FILE_URI>.css.
- The language client then calls commands.executeCommand('vscode.executeCompletionItemProvider', ...)
  - VS Code's CSS language server responds to this provider request.
  - The virtual text document provider provides CSS language server with virtual content, where all non-CSS code is replaced with whitespace.
  - The language client receives response from VS Code and sends it as the response.

With this approach, we are able to compute CSS auto-completion even if our code does not include any library that understands CSS. As VS Code updates its CSS language server, we get the latest CSS language support without having to update our code.

Let's now review the sample code.

## Request Forwarding sample

>Note: This sample assumes knowledge of the [Programmatic Language Features topic](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-programmatic-language-features.md) and the [Language Server extension guide](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-language-server-extension-guide.md). The code builds on top of [lsp-sample](https://github.com/microsoft/vscode-extension-samples/tree/main/lsp-sample).

The source code is available at [microsoft/vscode-extension-samples](https://github.com/microsoft/vscode-extension-samples/tree/main/lsp-embedded-request-forwarding).

Keeping a map between document's URI and their virtual documents, and provide them for corresponding requests:

```ts
const virtualDocumentContents = new Map<string, string>()

workspace.registerTextDocumentContentProvider('embedded-content', {
  provideTextDocumentContent: uri => {
    // Remove leading `/` and ending `.css` to get original URI
    const originalUri = uri.path.slice(1).slice(0, -4);
    const decodedUri = decodeURIComponent(originalUri);
    return virtualDocumentContents.get(decodedUri);
  }
})
```

By using the middleware option of the language client, we hijack the request for autocompletion:

## Request Forwarding sample (cont. 1)

```ts
let clientOptions: LanguageClientOptions = {
  documentSelector: [{ scheme: 'file', language: 'html' }],
  middleware: {
    provideCompletionItem: async (document, position, context, token, next) => {
      // If not in `<style>`, do not perform request forwarding
      if (!isInsideStyleRegion(htmlLanguageService, document.getText(), document.offsetAt(position))) {
        return await next(document, position, context, token);
      }

      const originalUri = document.uri.toString(true);
      virtualDocumentContents.set(originalUri, getCSSVirtualContent(htmlLanguageService, document.getText()));

      const vdocUriString = `embedded-content://css/${encodeURIComponent(
        originalUri
      )}.css`;
      const vdocUri = Uri.parse(vdocUriString);
      return await commands.executeCommand<CompletionList>(
        'vscode.executeCompletionItemProvider',
        vdocUri,
        position,
        context.triggerCharacter
      );
    }
  }
}
```
