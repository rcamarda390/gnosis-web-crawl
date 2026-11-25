---
title: "VS Code API: <a name=\"CodeActionKind\"></a><span class=\"code-item\" id=590>CodeActionKind</span> (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CodeActionKind\"></a><span class=\"code-item\" id=590>CodeActionKind</span> (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-167.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-169.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CodeActionKind"></a><span class="code-item" id=590>CodeActionKind</span> (cont. 4).

## <a name="CodeActionKind"></a><span class="code-item" id=590>CodeActionKind</span> (cont. 4)

<a name="CodeActionKind.Source"></a><span class="ts" id=598 data-target="#details-598" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Source</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a></span>
<div class="details collapse" id="details-598">
<div class="comment"><p>Base kind for source actions: <code>source</code></p>
<p>Source code actions apply to the entire file. They must be explicitly requested and will not show in the
normal <a href="https://code.visualstudio.com/docs/editor/editingevolved#_code-action">lightbulb</a> menu. Source actions
can be run on save using <code>editor.codeActionsOnSave</code> and are also shown in the <code>source</code> context menu.</p>
</div>
</div>

<a name="CodeActionKind.SourceFixAll"></a><span class="ts" id=600 data-target="#details-600" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">SourceFixAll</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a></span>
<div class="details collapse" id="details-600">
<div class="comment"><p>Base kind for auto-fix source actions: <code>source.fixAll</code>.</p>
<p>Fix all actions automatically fix errors that have a clear fix that do not require user input.
They should not suppress errors or perform unsafe fixes such as generating new types or classes.</p>
</div>
</div>

<a name="CodeActionKind.SourceOrganizeImports"></a><span class="ts" id=599 data-target="#details-599" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">SourceOrganizeImports</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a></span>
<div class="details collapse" id="details-599">
<div class="comment"><p>Base kind for an organize imports source action: <code>source.organizeImports</code>.</p>
</div>
</div>

#### Properties

## <a name="CodeActionKind"></a><span class="code-item" id=590>CodeActionKind</span> (cont. 5)

<a name="CodeActionKind.value"></a><span class="ts" id=605 data-target="#details-605" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-605">
<div class="comment"><p>String value of the kind, e.g. <code>&quot;refactor.extract.function&quot;</code>.</p>
</div>
</div>

#### Methods

<a name="CodeActionKind.append"></a><span class="ts" id=607 data-target="#details-607" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">append</span><span>(</span><span class="ident">parts</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a></span>
<div class="details collapse" id="details-607">
<div class="comment"><p>Create a new kind by appending a more specific selector to the current kind.</p>
<p>Does not modify the current kind.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">parts</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#CodeActionKind">CodeActionKind</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
