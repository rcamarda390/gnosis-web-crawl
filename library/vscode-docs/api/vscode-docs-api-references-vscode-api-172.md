---
title: "VS Code API: <a name=\"CodeActionProviderMetadata\"></a><span class=\"code-item\" id=648>CodeActionProviderMetadata</span> ("
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CodeActionProviderMetadata\"></a><span class=\"code-item\" id=648>CodeActionProviderMetadata</span> (."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-171.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-173.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CodeActionProviderMetadata"></a><span class="code-item" id=648>CodeActionProviderMetadata</span> (.

## <a name="CodeActionProviderMetadata"></a><span class="code-item" id=648>CodeActionProviderMetadata</span> (cont. 1)

<a name="CodeActionProviderMetadata.providedCodeActionKinds"></a><span class="ts" id=649 data-target="#details-649" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">providedCodeActionKinds</span><span>?</span><span>: </span>readonly <a class="type-ref" href="#CodeActionKind">CodeActionKind</a>[]</span>
<div class="details collapse" id="details-649">
<div class="comment"><p>List of <a href="#CodeActionKind">CodeActionKinds</a> that a <a href="#CodeActionProvider">CodeActionProvider</a> may return.</p>
<p>This list is used to determine if a given <code>CodeActionProvider</code> should be invoked or not.
To avoid unnecessary computation, every <code>CodeActionProvider</code> should list use <code>providedCodeActionKinds</code>. The
list of kinds may either be generic, such as <code>[CodeActionKind.Refactor]</code>, or list out every kind provided,
such as <code>[CodeActionKind.Refactor.Extract.append(&#39;function&#39;), CodeActionKind.Refactor.Extract.append(&#39;constant&#39;), ...]</code>.</p>
</div>
</div>

## <a name="CodeActionTriggerKind"></a><span class="code-item" id=615>CodeActionTriggerKind</span>

<div class="comment"><p>The reason why code actions were requested.</p>
</div>

#### Enumeration Members

<a name="CodeActionTriggerKind.Invoke"></a><span class="ts" id=616 data-target="#details-616" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Invoke</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-616">
<div class="comment"><p>Code actions were explicitly requested by the user or by an extension.</p>
</div>
</div>

<a name="CodeActionTriggerKind.Automatic"></a><span class="ts" id=617 data-target="#details-617" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Automatic</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-617">
<div class="comment"><p>Code actions were requested automatically.</p>
<p>This typically happens when current selection in a file changes, but can
also be triggered when file content changes.</p>
</div>
</div>
