---
title: "VS Code API: <a name=\"CustomDocumentOpenContext\"></a><span class=\"code-item\" id=2520>CustomDocumentOpenContext</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CustomDocumentOpenContext\"></a><span class=\"code-item\" id=2520>CustomDocumentOpenContext</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-202.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-204.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CustomDocumentOpenContext"></a><span class="code-item" id=2520>CustomDocumentOpenContext</span>.

## <a name="CustomDocumentOpenContext"></a><span class="code-item" id=2520>CustomDocumentOpenContext</span>

<div class="comment"><p>Additional information about the opening custom document.</p>
</div>

#### Properties

<a name="CustomDocumentOpenContext.backupId"></a><span class="ts" id=2521 data-target="#details-2521" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">backupId</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2521">
<div class="comment"><p>The id of the backup to restore the document from or <code>undefined</code> if there is no backup.</p>
<p>If this is provided, your extension should restore the editor from the backup instead of reading the file
from the user&#39;s workspace.</p>
</div>
</div>

<a name="CustomDocumentOpenContext.untitledDocumentData"></a><span class="ts" id=2522 data-target="#details-2522" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">untitledDocumentData</span><span>: </span><span class="type-ref-ts">Uint8Array</span>&lt;<span class="type-ref-ts">ArrayBufferLike</span>&gt;</span>
<div class="details collapse" id="details-2522">
<div class="comment"><p>If the URI is an untitled file, this will be populated with the byte data of that file</p>
<p>If this is provided, your extension should utilize this byte data rather than executing fs APIs on the URI passed in</p>
</div>
</div>

## <a name="CustomEditorProvider"></a><span class="code-item" id=2535>CustomEditorProvider&lt;T&gt;</span>

<div class="comment"><p>Provider for editable custom editors that use a custom document model.</p>
<p>Custom editors use <a href="#CustomDocument">CustomDocument</a> as their document model instead of a <a href="#TextDocument">TextDocument</a>.
This gives extensions full control over actions such as edit, save, and backup.</p>
<p>You should use this type of custom editor when dealing with binary files or more complex scenarios. For simple
text based documents, use <a href="#CustomTextEditorProvider">CustomTextEditorProvider</a> instead.</p>
</div>

#### Events
