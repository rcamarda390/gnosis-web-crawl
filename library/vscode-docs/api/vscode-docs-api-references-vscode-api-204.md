---
title: "VS Code API: <a name=\"CustomEditorProvider\"></a><span class=\"code-item\" id=2535>CustomEditorProvider&lt;T&gt;</span> (co"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CustomEditorProvider\"></a><span class=\"code-item\" id=2535>CustomEditorProvider&lt;T&gt;</span> (co."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-203.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-205.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CustomEditorProvider"></a><span class="code-item" id=2535>CustomEditorProvider&lt;T&gt;</span> (co.

## <a name="CustomEditorProvider"></a><span class="code-item" id=2535>CustomEditorProvider&lt;T&gt;</span> (cont. 1)

<a name="CustomEditorProvider.onDidChangeCustomDocument"></a><span class="ts" id=2537 data-target="#details-2537" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeCustomDocument</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#CustomDocumentEditEvent&amp;lt;T&amp;gt;">CustomDocumentEditEvent</a>&lt;<span class="type-ref">T</span>&gt;&gt; &#124; <a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#CustomDocumentContentChangeEvent&amp;lt;T&amp;gt;">CustomDocumentContentChangeEvent</a>&lt;<span class="type-ref">T</span>&gt;&gt;</span>
<div class="details collapse" id="details-2537">
<div class="comment"><p>Signal that an edit has occurred inside a custom editor.</p>
<p>This event must be fired by your extension whenever an edit happens in a custom editor. An edit can be
anything from changing some text, to cropping an image, to reordering a list. Your extension is free to
define what an edit is and what data is stored on each edit.</p>
<p>Firing <a href="#CustomEditorProvider.onDidChangeCustomDocument">onDidChangeCustomDocument</a> causes the
editors to be marked as being dirty. This is cleared when the user either saves or reverts the file.</p>
<p>Editors that support undo/redo must fire a <a href="#CustomDocumentEditEvent">CustomDocumentEditEvent</a> whenever an edit happens. This allows
users to undo and redo the edit using the editor&#39;s standard keyboard shortcuts. The editor will also mark
the editor as no longer being dirty if the user undoes all edits to the last saved state.</p>
<p>Editors that support editing but cannot use the editor&#39;s standard undo/redo mechanism must fire a <a href="#CustomDocumentContentChangeEvent">CustomDocumentContentChangeEvent</a>.
The only way for a user to clear the dirty state of an editor that does not support undo/redo is to either

## <a name="CustomEditorProvider"></a><span class="code-item" id=2535>CustomEditorProvider&lt;T&gt;</span> (cont. 2)

<code>save</code> or <code>revert</code> the file.</p>
<p>An editor should only ever fire <a href="#CustomDocumentEditEvent">CustomDocumentEditEvent</a> events, or only ever fire <a href="#CustomDocumentContentChangeEvent">CustomDocumentContentChangeEvent</a> events.</p>
</div>
</div>

#### Methods
