---
title: "VS Code API: <a name=\"CodeAction\"></a><span class=\"code-item\" id=622>CodeAction</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CodeAction\"></a><span class=\"code-item\" id=622>CodeAction</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-164.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-166.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CodeAction"></a><span class="code-item" id=622>CodeAction</span> (cont. 3).

## <a name="CodeAction"></a><span class="code-item" id=622>CodeAction</span> (cont. 3)

<a name="CodeAction.isPreferred"></a><span class="ts" id=632 data-target="#details-632" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isPreferred</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-632">
<div class="comment"><p>Marks this as a preferred action. Preferred actions are used by the <code>auto fix</code> command and can be targeted
by keybindings.</p>
<p>A quick fix should be marked preferred if it properly addresses the underlying error.
A refactoring should be marked preferred if it is the most reasonable choice of actions to take.</p>
</div>
</div>

<a name="CodeAction.kind"></a><span class="ts" id=631 data-target="#details-631" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">kind</span><span>?</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a></span>
<div class="details collapse" id="details-631">
<div class="comment"><p><a href="#CodeActionKind">Kind</a> of the code action.</p>
<p>Used to filter code actions.</p>
</div>
</div>

<a name="CodeAction.title"></a><span class="ts" id=627 data-target="#details-627" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">title</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-627">
<div class="comment"><p>A short, human-readable, title for this code action.</p>
</div>
</div>

## <a name="CodeActionContext"></a><span class="code-item" id=618>CodeActionContext</span>

<div class="comment"><p>Contains additional diagnostic information about the context in which
a <a href="#CodeActionProvider.provideCodeActions">code action</a> is run.</p>
</div>

#### Properties

<a name="CodeActionContext.diagnostics"></a><span class="ts" id=620 data-target="#details-620" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">diagnostics</span><span>: </span>readonly <a class="type-ref" href="#Diagnostic">Diagnostic</a>[]</span>
<div class="details collapse" id="details-620">
<div class="comment"><p>An array of diagnostics.</p>
</div>
</div>

<a name="CodeActionContext.only"></a><span class="ts" id=621 data-target="#details-621" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">only</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a></span>
<div class="details collapse" id="details-621">
<div class="comment"><p>Requested kind of actions to return.</p>
<p>Actions not of this kind are filtered out before being shown by the <a href="https://code.visualstudio.com/docs/editor/editingevolved#_code-action">lightbulb</a>.</p>
</div>
</div>

<a name="CodeActionContext.triggerKind"></a><span class="ts" id=619 data-target="#details-619" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">triggerKind</span><span>: </span><a class="type-ref" href="#CodeActionTriggerKind">CodeActionTriggerKind</a></span>
<div class="details collapse" id="details-619">
<div class="comment"><p>The reason why code actions were requested.</p>
</div>
</div>
