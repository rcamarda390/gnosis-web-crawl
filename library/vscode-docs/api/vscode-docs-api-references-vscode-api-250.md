---
title: "VS Code API: <a name=\"DiagnosticRelatedInformation\"></a><span class=\"code-item\" id=1755>DiagnosticRelatedInformation</sp"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DiagnosticRelatedInformation\"></a><span class=\"code-item\" id=1755>DiagnosticRelatedInformation</sp."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-249.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-251.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DiagnosticRelatedInformation"></a><span class="code-item" id=1755>DiagnosticRelatedInformation</sp.

## <a name="DiagnosticRelatedInformation"></a><span class="code-item" id=1755>DiagnosticRelatedInformation</span> (cont. 1)

<a name="DiagnosticRelatedInformation.location"></a><span class="ts" id=1760 data-target="#details-1760" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">location</span><span>: </span><a class="type-ref" href="#Location">Location</a></span>
<div class="details collapse" id="details-1760">
<div class="comment"><p>The location of this related diagnostic information.</p>
</div>
</div>

<a name="DiagnosticRelatedInformation.message"></a><span class="ts" id=1761 data-target="#details-1761" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1761">
<div class="comment"><p>The message of this related diagnostic information.</p>
</div>
</div>

## <a name="DiagnosticSeverity"></a><span class="code-item" id=1750>DiagnosticSeverity</span>

<div class="comment"><p>Represents the severity of diagnostics.</p>
</div>

#### Enumeration Members

<a name="DiagnosticSeverity.Error"></a><span class="ts" id=1751 data-target="#details-1751" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Error</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-1751">
<div class="comment"><p>Something not allowed by the rules of a language or other means.</p>
</div>
</div>

<a name="DiagnosticSeverity.Warning"></a><span class="ts" id=1752 data-target="#details-1752" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Warning</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-1752">
<div class="comment"><p>Something suspicious but allowed.</p>
</div>
</div>

<a name="DiagnosticSeverity.Information"></a><span class="ts" id=1753 data-target="#details-1753" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Information</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-1753">
<div class="comment"><p>Something to inform about but not a problem.</p>
</div>
</div>

<a name="DiagnosticSeverity.Hint"></a><span class="ts" id=1754 data-target="#details-1754" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Hint</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-1754">
<div class="comment"><p>Something to hint to a better way of doing it, like proposing
a refactoring.</p>
</div>
</div>
