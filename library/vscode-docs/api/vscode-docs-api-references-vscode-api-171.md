---
title: "VS Code API: <a name=\"CodeActionProvider\"></a><span class=\"code-item\" id=636>CodeActionProvider&lt;T&gt;</span> (cont. 3"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CodeActionProvider\"></a><span class=\"code-item\" id=636>CodeActionProvider&lt;T&gt;</span> (cont. 3."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-170.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-172.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CodeActionProvider"></a><span class="code-item" id=636>CodeActionProvider&lt;T&gt;</span> (cont. 3.

## <a name="CodeActionProvider"></a><span class="code-item" id=636>CodeActionProvider&lt;T&gt;</span> (cont. 3)

<a name="CodeActionProvider.resolveCodeAction"></a><span class="ts" id=645 data-target="#details-645" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resolveCodeAction</span><span>(</span><span class="ident">codeAction</span><span>: </span><span class="type-ref">T</span>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-645">
<div class="comment"><p>Given a code action fill in its <a href="#CodeAction.edit">edit</a>-property. Changes to
all other properties, like title, are ignored. A code action that has an edit
will not be resolved.</p>
<p><em>Note</em> that a code action provider that returns commands, not code actions, cannot successfully
implement this function. Returning commands is deprecated and instead code actions should be
returned.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">codeAction</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>A code action.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>The resolved code action or a thenable that resolves to such. It is OK to return the given
<code>item</code>. When no result is returned, the given <code>item</code> will be used.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="CodeActionProviderMetadata"></a><span class="code-item" id=648>CodeActionProviderMetadata</span>

<div class="comment"><p>Metadata about the type of code actions that a <a href="#CodeActionProvider">CodeActionProvider</a> provides.</p>
</div>

#### Properties

<a name="CodeActionProviderMetadata.documentation"></a><span class="ts" id=650 data-target="#details-650" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">documentation</span><span>?</span><span>: </span>ReadonlyArray&lt;{command: <a class="type-ref" href="#Command">Command</a>, kind: <a class="type-ref" href="#CodeActionKind">CodeActionKind</a>}&gt;</span>
<div class="details collapse" id="details-650">
<div class="comment"><p>Static documentation for a class of code actions.</p>
<p>Documentation from the provider is shown in the code actions menu if either:</p>
<ul>
<li><p>Code actions of <code>kind</code> are requested by the editor. In this case, the editor will show the documentation that
most closely matches the requested code action kind. For example, if a provider has documentation for
both <code>Refactor</code> and <code>RefactorExtract</code>, when the user requests code actions for <code>RefactorExtract</code>,
the editor will use the documentation for <code>RefactorExtract</code> instead of the documentation for <code>Refactor</code>.</p>
</li>
<li><p>Any code actions of <code>kind</code> are returned by the provider.</p>
</li>
</ul>
<p>At most one documentation entry will be shown per provider.</p>
</div>
</div>
