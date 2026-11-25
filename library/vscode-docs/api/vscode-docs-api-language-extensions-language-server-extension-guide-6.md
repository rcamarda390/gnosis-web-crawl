---
title: "Language Server Extension Guide: Adding a Simple Validation"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/language-extensions/language-server-extension-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Language Server Extension Guide: Adding a Simple Validation."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-language-server-extension-guide.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-language-server-extension-guide-5.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-language-server-extension-guide-7.md
---

# Language Server Extension Guide

> Source: https://code.visualstudio.com/api/language-extensions/language-server-extension-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Language Server Extension Guide: Adding a Simple Validation.

## Adding a Simple Validation

To add document validation to the server, register a handler for textDocument/diagnostic requests. With pull diagnostics, the client decides when it needs fresh results, for example after you open or edit a document. The TextDocuments manager keeps the server's copy of the document up to date, so the handler can validate its current contents.

The diagnosticProvider capability in the initialization code tells the client that the server supports these requests. This example sets interFileDependencies to false because each document is validated independently, and workspaceDiagnostics to false because it does not provide workspace-wide diagnostics.

The handler calls validateTextDocument, which flags uppercase words of two or more letters, and returns the results to the client:

## Adding a Simple Validation (cont. 1)

```typescript
// This handler is called when the client requests diagnostics for a document.
connection.languages.diagnostics.on(async (params): Promise<DocumentDiagnosticReport> => {
  const document = documents.get(params.textDocument.uri);
  if (document !== undefined) {
    return {
      kind: DocumentDiagnosticReportKind.Full,
      items: await validateTextDocument(document)
    };
  } else {
    // This example only validates open documents managed by TextDocuments.
    // Return an empty report for documents we don't know.
    return {
      kind: DocumentDiagnosticReportKind.Full,
      items: []
    };
  }
});

async function validateTextDocument(textDocument: TextDocument): Promise<Diagnostic[]> {
  // In this simple example we get the settings for every validate run.
  let settings = await getDocumentSettings(textDocument.uri);

  // The validator creates diagnostics for all uppercase words length 2 and more
  let text = textDocument.getText();
  let pattern = /\b[A-Z]{2,}\b/g;
  let m: RegExpExecArray | null;

  let problems = 0;
  let diagnostics: Diagnostic[] = [];
  while ((m = pattern.exec(text)) && problems < settings.maxNumberOfProblems) {
    problems++;
    let diagnostic: Diagnostic = {
      severity: DiagnosticSeverity.Warning,
      range: {
        start: textDocument.positionAt(m.index),
        end: textDocument.positionAt(m.index + m[0].length)
      },
      message: `${m[0]} is all uppercase.`,
      source: 'ex'
    };
    if (hasDiagnosticRelatedInformationCapability) {
      diagnostic.relatedInformation = [
        {
          location: {
            uri: textDocument.uri,
            range: Object.assign({}, diagnostic.range)
          },
          message: 'Spelling matters'
        },
        {
          location: {
            uri: textDocument.uri,
            range: Object.assign({}, diagnostic.range)
          },
          message: 'Particularly for names'
        }
      ];
    }
    diagnostics.push(diagnostic);
  }

  return diagnostics;
}
```

## Adding a Simple Validation (cont. 2)

A full report replaces the previous diagnostics for the document. Returning an empty items array clears any previous problems. Unlike the push model, the server does not send diagnostics from a document-change listener; it returns them in response to the client's request.
