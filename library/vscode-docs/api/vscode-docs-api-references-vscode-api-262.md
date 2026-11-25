---
title: "VS Code API: <a name=\"DocumentHighlight\"></a><span class=\"code-item\" id=791>DocumentHighlight</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentHighlight\"></a><span class=\"code-item\" id=791>DocumentHighlight</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-261.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-263.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentHighlight"></a><span class="code-item" id=791>DocumentHighlight</span> (cont. 1).

## <a name="DocumentHighlight"></a><span class="code-item" id=791>DocumentHighlight</span> (cont. 1)

<a name="DocumentHighlight.kind"></a><span class="ts" id=797 data-target="#details-797" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">kind</span><span>?</span><span>: </span><a class="type-ref" href="#DocumentHighlightKind">DocumentHighlightKind</a></span>
<div class="details collapse" id="details-797">
<div class="comment"><p>The highlight kind, default is <a href="#DocumentHighlightKind.Text">text</a>.</p>
</div>
</div>

<a name="DocumentHighlight.range"></a><span class="ts" id=796 data-target="#details-796" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-796">
<div class="comment"><p>The range this highlight applies to.</p>
</div>
</div>

## <a name="DocumentHighlightKind"></a><span class="code-item" id=787>DocumentHighlightKind</span>

<div class="comment"><p>A document highlight kind.</p>
</div>

#### Enumeration Members

<a name="DocumentHighlightKind.Text"></a><span class="ts" id=788 data-target="#details-788" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Text</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-788">
<div class="comment"><p>A textual occurrence.</p>
</div>
</div>

<a name="DocumentHighlightKind.Read"></a><span class="ts" id=789 data-target="#details-789" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Read</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-789">
<div class="comment"><p>Read-access of a symbol, like reading a variable.</p>
</div>
</div>

<a name="DocumentHighlightKind.Write"></a><span class="ts" id=790 data-target="#details-790" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Write</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-790">
<div class="comment"><p>Write-access of a symbol, like writing to a variable.</p>
</div>
</div>
