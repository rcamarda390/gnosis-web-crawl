---
title: "VS Code API: <a name=\"TextEditorOptions\"></a><span class=\"code-item\" id=197>TextEditorOptions</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextEditorOptions\"></a><span class=\"code-item\" id=197>TextEditorOptions</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-645.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-647.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextEditorOptions"></a><span class="code-item" id=197>TextEditorOptions</span>.

## <a name="TextEditorOptions"></a><span class="code-item" id=197>TextEditorOptions</span>

<div class="comment"><p>Represents a <a href="#TextEditor">text editor</a>&#39;s <a href="#TextEditor.options">options</a>.</p>
</div>

#### Properties

<a name="TextEditorOptions.cursorStyle"></a><span class="ts" id=201 data-target="#details-201" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">cursorStyle</span><span>?</span><span>: </span><a class="type-ref" href="#TextEditorCursorStyle">TextEditorCursorStyle</a></span>
<div class="details collapse" id="details-201">
<div class="comment"><p>The rendering style of the cursor in this editor.
When getting a text editor&#39;s options, this property will always be present.
When setting a text editor&#39;s options, this property is optional.</p>
</div>
</div>

<a name="TextEditorOptions.indentSize"></a><span class="ts" id=199 data-target="#details-199" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">indentSize</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-199">
<div class="comment"><p>The number of spaces to insert when <a href="#TextEditorOptions.insertSpaces">insertSpaces</a> is true.</p>
<p>When getting a text editor&#39;s options, this property will always be a number (resolved).
When setting a text editor&#39;s options, this property is optional and it can be a number or <code>&quot;tabSize&quot;</code>.</p>
</div>
</div>

## <a name="TextEditorOptions"></a><span class="code-item" id=197>TextEditorOptions</span> (cont. 1)

<a name="TextEditorOptions.insertSpaces"></a><span class="ts" id=200 data-target="#details-200" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">insertSpaces</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-200">
<div class="comment"><p>When pressing Tab insert <a href="#TextEditorOptions.tabSize">n</a> spaces.
When getting a text editor&#39;s options, this property will always be a boolean (resolved).
When setting a text editor&#39;s options, this property is optional and it can be a boolean or <code>&quot;auto&quot;</code>.</p>
</div>
</div>

<a name="TextEditorOptions.lineNumbers"></a><span class="ts" id=202 data-target="#details-202" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">lineNumbers</span><span>?</span><span>: </span><a class="type-ref" href="#TextEditorLineNumbersStyle">TextEditorLineNumbersStyle</a></span>
<div class="details collapse" id="details-202">
<div class="comment"><p>Render relative line numbers w.r.t. the current line number.
When getting a text editor&#39;s options, this property will always be present.
When setting a text editor&#39;s options, this property is optional.</p>
</div>
</div>

## <a name="TextEditorOptions"></a><span class="code-item" id=197>TextEditorOptions</span> (cont. 2)

<a name="TextEditorOptions.tabSize"></a><span class="ts" id=198 data-target="#details-198" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tabSize</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-198">
<div class="comment"><p>The size in spaces a tab takes. This is used for two purposes:</p>
<ul>
<li>the rendering width of a tab character;</li>
<li>the number of spaces to insert when <a href="#TextEditorOptions.insertSpaces">insertSpaces</a> is true
and <code>indentSize</code> is set to <code>&quot;tabSize&quot;</code>.</li>
</ul>
<p>When getting a text editor&#39;s options, this property will always be a number (resolved).
When setting a text editor&#39;s options, this property is optional and it can be a number or <code>&quot;auto&quot;</code>.</p>
</div>
</div>
