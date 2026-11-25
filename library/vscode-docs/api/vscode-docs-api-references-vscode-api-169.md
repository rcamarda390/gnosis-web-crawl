---
title: "VS Code API: <a name=\"CodeActionKind\"></a><span class=\"code-item\" id=590>CodeActionKind</span> (cont. 6)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CodeActionKind\"></a><span class=\"code-item\" id=590>CodeActionKind</span> (cont. 6)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-168.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-170.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CodeActionKind"></a><span class="code-item" id=590>CodeActionKind</span> (cont. 6).

## <a name="CodeActionKind"></a><span class="code-item" id=590>CodeActionKind</span> (cont. 6)

<a name="CodeActionKind.contains"></a><span class="ts" id=613 data-target="#details-613" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">contains</span><span>(</span><span class="ident">other</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a><span>)</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-613">
<div class="comment"><p>Checks if <code>other</code> is a sub-kind of this <code>CodeActionKind</code>.</p>
<p>The kind <code>&quot;refactor.extract&quot;</code> for example contains <code>&quot;refactor.extract&quot;</code> and &quot;refactor.extract.function&quot;<code>, but not </code>&quot;unicorn.refactor.extract&quot;<code>, or </code>&quot;refactor.extractAll&quot;<code>or</code>refactor.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">other</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a></td><td><div class="comment"><p>Kind to check.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">boolean</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="CodeActionKind"></a><span class="code-item" id=590>CodeActionKind</span> (cont. 7)

<a name="CodeActionKind.intersects"></a><span class="ts" id=610 data-target="#details-610" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">intersects</span><span>(</span><span class="ident">other</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a><span>)</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-610">
<div class="comment"><p>Checks if this code action kind intersects <code>other</code>.</p>
<p>The kind <code>&quot;refactor.extract&quot;</code> for example intersects <code>refactor</code>, <code>&quot;refactor.extract&quot;</code> and <code>&quot;refactor.extract.function&quot;</code>,
but not <code>&quot;unicorn.refactor.extract&quot;</code>, or <code>&quot;refactor.extractAll&quot;</code>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">other</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a></td><td><div class="comment"><p>Kind to check.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">boolean</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="CodeActionProvider"></a><span class="code-item" id=636>CodeActionProvider&lt;T&gt;</span>

<div class="comment"><p>Provides contextual actions for code. Code actions typically either fix problems or beautify/refactor code.</p>
<p>Code actions are surfaced to users in a few different ways:</p>
<ul>
<li>The <a href="https://code.visualstudio.com/docs/editor/editingevolved#_code-action">lightbulb</a> feature, which shows
a list of code actions at the current cursor position. The lightbulb&#39;s list of actions includes both quick fixes
and refactorings.</li>
<li>As commands that users can run, such as <code>Refactor</code>. Users can run these from the command palette or with keybindings.</li>
<li>As source actions, such <code>Organize Imports</code>.</li>
<li><a href="#CodeActionKind.QuickFix">Quick fixes</a> are shown in the problems view.</li>
<li>Change applied on save by the <code>editor.codeActionsOnSave</code> setting.</li>
</ul>
</div>

#### Methods
