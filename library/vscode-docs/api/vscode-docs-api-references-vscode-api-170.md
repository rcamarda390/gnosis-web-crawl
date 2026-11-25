---
title: "VS Code API: <a name=\"CodeActionProvider\"></a><span class=\"code-item\" id=636>CodeActionProvider&lt;T&gt;</span> (cont. 1"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CodeActionProvider\"></a><span class=\"code-item\" id=636>CodeActionProvider&lt;T&gt;</span> (cont. 1."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-169.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-171.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CodeActionProvider"></a><span class="code-item" id=636>CodeActionProvider&lt;T&gt;</span> (cont. 1.

## <a name="CodeActionProvider"></a><span class="code-item" id=636>CodeActionProvider&lt;T&gt;</span> (cont. 1)

<a name="CodeActionProvider.provideCodeActions"></a><span class="ts" id=639 data-target="#details-639" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideCodeActions</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a> &#124; <a class="type-ref" href="#Selection">Selection</a>, <span class="ident">context</span><span>: </span><a class="type-ref" href="#CodeActionContext">CodeActionContext</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;Array&lt;<a class="type-ref" href="#Command">Command</a> &#124; <span class="type-ref">T</span>&gt;&gt;</span>
<div class="details collapse" id="details-639">
<div class="comment"><p>Get code actions for a given range in a document.</p>
<p>Only return code actions that are relevant to user for the requested range. Also keep in mind how the
returned code actions will appear in the UI. The lightbulb widget and <code>Refactor</code> commands for instance show
returned code actions as a list, so do not return a large number of code actions that will overwhelm the user.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document in which the command was invoked.</p>
</div></td></tr>

## <a name="CodeActionProvider"></a><span class="code-item" id=636>CodeActionProvider&lt;T&gt;</span> (cont. 2)

<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a> &#124; <a class="type-ref" href="#Selection">Selection</a></td><td><div class="comment"><p>The selector or range for which the command was invoked. This will always be a
<a href="#Selection">selection</a> if the actions are being requested in the currently active editor.</p>
</div></td></tr>
<tr><td><span class="ident">context</span><span>: </span><a class="type-ref" href="#CodeActionContext">CodeActionContext</a></td><td><div class="comment"><p>Provides additional information about what code actions are being requested. You can use this
to see what specific type of code actions are being requested by the editor in order to return more relevant
actions and avoid returning irrelevant code actions that the editor will discard.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;Array&lt;<a class="type-ref" href="#Command">Command</a> &#124; <span class="type-ref">T</span>&gt;&gt;</td><td><div class="comment"><p>An array of code actions, such as quick fixes or refactorings. The lack of a result can be signaled
by returning <code>undefined</code>, <code>null</code>, or an empty array.</p>
<p>We also support returning <code>Command</code> for legacy reasons, however all new extensions should return
<code>CodeAction</code> object instead.</p>
</div></td></tr>
</table>
</div>
</div>
