---
title: "VS Code API: <a name=\"DocumentPasteEdit\"></a><span class=\"code-item\" id=1624>DocumentPasteEdit</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentPasteEdit\"></a><span class=\"code-item\" id=1624>DocumentPasteEdit</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-266.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-268.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentPasteEdit"></a><span class="code-item" id=1624>DocumentPasteEdit</span> (cont. 2).

## <a name="DocumentPasteEdit"></a><span class="code-item" id=1624>DocumentPasteEdit</span> (cont. 2)

<a name="DocumentPasteEdit.yieldTo"></a><span class="ts" id=1634 data-target="#details-1634" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">yieldTo</span><span>?</span><span>: </span>readonly <a class="type-ref" href="#DocumentDropOrPasteEditKind">DocumentDropOrPasteEditKind</a>[]</span>
<div class="details collapse" id="details-1634">
<div class="comment"><p>Controls ordering when multiple paste edits can potentially be applied.</p>
<p>If this edit yields to another, it will be shown lower in the list of possible paste edits shown to the user.</p>
</div>
</div>

## <a name="DocumentPasteEditContext"></a><span class="code-item" id=1602>DocumentPasteEditContext</span>

<div class="comment"><p>Additional information about the paste operation.</p>
</div>

#### Properties

<a name="DocumentPasteEditContext.only"></a><span class="ts" id=1603 data-target="#details-1603" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">only</span><span>: </span><a class="type-ref" href="#DocumentDropOrPasteEditKind">DocumentDropOrPasteEditKind</a></span>
<div class="details collapse" id="details-1603">
<div class="comment"><p>Requested kind of paste edits to return.</p>
<p>When a explicit kind if requested by <a href="#DocumentPasteTriggerKind.PasteAs">PasteAs</a>, providers are
encourage to be more flexible when generating an edit of the requested kind.</p>
</div>
</div>

<a name="DocumentPasteEditContext.triggerKind"></a><span class="ts" id=1604 data-target="#details-1604" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">triggerKind</span><span>: </span><a class="type-ref" href="#DocumentPasteTriggerKind">DocumentPasteTriggerKind</a></span>
<div class="details collapse" id="details-1604">
<div class="comment"><p>The reason why paste edits were requested.</p>
</div>
</div>

## <a name="DocumentPasteEditProvider"></a><span class="code-item" id=1605>DocumentPasteEditProvider&lt;T&gt;</span>

<div class="comment"><p>Provider invoked when the user copies or pastes in a <a href="#TextDocument">TextDocument</a>.</p>
</div>

#### Methods
