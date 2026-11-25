---
title: "VS Code API: <a name=\"CodeActionKind\"></a><span class=\"code-item\" id=590>CodeActionKind</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CodeActionKind\"></a><span class=\"code-item\" id=590>CodeActionKind</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-166.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-168.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CodeActionKind"></a><span class="code-item" id=590>CodeActionKind</span> (cont. 2).

## <a name="CodeActionKind"></a><span class="code-item" id=590>CodeActionKind</span> (cont. 2)

<a name="CodeActionKind.Refactor"></a><span class="ts" id=593 data-target="#details-593" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Refactor</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a></span>
<div class="details collapse" id="details-593">
<div class="comment"><p>Base kind for refactoring actions: <code>refactor</code></p>
<p>Refactoring actions are shown in the refactoring context menu.</p>
</div>
</div>

<a name="CodeActionKind.RefactorExtract"></a><span class="ts" id=594 data-target="#details-594" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">RefactorExtract</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a></span>
<div class="details collapse" id="details-594">
<div class="comment"><p>Base kind for refactoring extraction actions: <code>refactor.extract</code></p>
<p>Example extract actions:</p>
<ul>
<li>Extract method</li>
<li>Extract function</li>
<li>Extract variable</li>
<li>Extract interface from class</li>
<li>...</li>
</ul>
</div>
</div>

<a name="CodeActionKind.RefactorInline"></a><span class="ts" id=595 data-target="#details-595" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">RefactorInline</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a></span>
<div class="details collapse" id="details-595">
<div class="comment"><p>Base kind for refactoring inline actions: <code>refactor.inline</code></p>
<p>Example inline actions:</p>
<ul>
<li>Inline function</li>
<li>Inline variable</li>
<li>Inline constant</li>
<li>...</li>
</ul>
</div>
</div>

## <a name="CodeActionKind"></a><span class="code-item" id=590>CodeActionKind</span> (cont. 3)

<a name="CodeActionKind.RefactorMove"></a><span class="ts" id=596 data-target="#details-596" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">RefactorMove</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a></span>
<div class="details collapse" id="details-596">
<div class="comment"><p>Base kind for refactoring move actions: <code>refactor.move</code></p>
<p>Example move actions:</p>
<ul>
<li>Move a function to a new file</li>
<li>Move a property between classes</li>
<li>Move method to base class</li>
<li>...</li>
</ul>
</div>
</div>

<a name="CodeActionKind.RefactorRewrite"></a><span class="ts" id=597 data-target="#details-597" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">RefactorRewrite</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a></span>
<div class="details collapse" id="details-597">
<div class="comment"><p>Base kind for refactoring rewrite actions: <code>refactor.rewrite</code></p>
<p>Example rewrite actions:</p>
<ul>
<li>Convert JavaScript function to class</li>
<li>Add or remove parameter</li>
<li>Encapsulate field</li>
<li>Make method static</li>
<li>...</li>
</ul>
</div>
</div>
