---
title: "VS Code API: <a name=\"Diagnostic\"></a><span class=\"code-item\" id=1765>Diagnostic</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Diagnostic\"></a><span class=\"code-item\" id=1765>Diagnostic</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-244.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-246.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Diagnostic"></a><span class="code-item" id=1765>Diagnostic</span> (cont. 2).

## <a name="Diagnostic"></a><span class="code-item" id=1765>Diagnostic</span> (cont. 2)

<a name="Diagnostic.relatedInformation"></a><span class="ts" id=1779 data-target="#details-1779" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">relatedInformation</span><span>?</span><span>: </span><a class="type-ref" href="#DiagnosticRelatedInformation">DiagnosticRelatedInformation</a>[]</span>
<div class="details collapse" id="details-1779">
<div class="comment"><p>An array of related diagnostic information, e.g. when symbol-names within
a scope collide all definitions can be marked via this property.</p>
</div>
</div>

<a name="Diagnostic.severity"></a><span class="ts" id=1773 data-target="#details-1773" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">severity</span><span>: </span><a class="type-ref" href="#DiagnosticSeverity">DiagnosticSeverity</a></span>
<div class="details collapse" id="details-1773">
<div class="comment"><p>The severity, default is <a href="#DiagnosticSeverity.Error">error</a>.</p>
</div>
</div>

<a name="Diagnostic.source"></a><span class="ts" id=1774 data-target="#details-1774" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">source</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1774">
<div class="comment"><p>A human-readable string describing the source of this
diagnostic, e.g. &#39;typescript&#39; or &#39;super lint&#39;.</p>
</div>
</div>

<a name="Diagnostic.tags"></a><span class="ts" id=1780 data-target="#details-1780" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tags</span><span>?</span><span>: </span><a class="type-ref" href="#DiagnosticTag">DiagnosticTag</a>[]</span>
<div class="details collapse" id="details-1780">
<div class="comment"><p>Additional metadata about the diagnostic.</p>
</div>
</div>

## <a name="DiagnosticChangeEvent"></a><span class="code-item" id=1748>DiagnosticChangeEvent</span>

<div class="comment"><p>The event that is fired when diagnostics change.</p>
</div>

#### Properties

<a name="DiagnosticChangeEvent.uris"></a><span class="ts" id=1749 data-target="#details-1749" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uris</span><span>: </span>readonly <a class="type-ref" href="#Uri">Uri</a>[]</span>
<div class="details collapse" id="details-1749">
<div class="comment"><p>An array of resources for which diagnostics have changed.</p>
</div>
</div>
