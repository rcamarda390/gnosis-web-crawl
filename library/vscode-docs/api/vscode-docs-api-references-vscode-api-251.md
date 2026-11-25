---
title: "VS Code API: <a name=\"DiagnosticTag\"></a><span class=\"code-item\" id=1762>DiagnosticTag</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DiagnosticTag\"></a><span class=\"code-item\" id=1762>DiagnosticTag</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-250.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-252.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DiagnosticTag"></a><span class="code-item" id=1762>DiagnosticTag</span>.

## <a name="DiagnosticTag"></a><span class="code-item" id=1762>DiagnosticTag</span>

<div class="comment"><p>Additional metadata about the type of a diagnostic.</p>
</div>

#### Enumeration Members

<a name="DiagnosticTag.Unnecessary"></a><span class="ts" id=1763 data-target="#details-1763" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Unnecessary</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-1763">
<div class="comment"><p>Unused or unnecessary code.</p>
<p>Diagnostics with this tag are rendered faded out. The amount of fading
is controlled by the <code>&quot;editorUnnecessaryCode.opacity&quot;</code> theme color. For
example, <code>&quot;editorUnnecessaryCode.opacity&quot;: &quot;#000000c0&quot;</code> will render the
code with 75% opacity. For high contrast themes, use the
<code>&quot;editorUnnecessaryCode.border&quot;</code> theme color to underline unnecessary code
instead of fading it out.</p>
</div>
</div>

<a name="DiagnosticTag.Deprecated"></a><span class="ts" id=1764 data-target="#details-1764" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Deprecated</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-1764">
<div class="comment"><p>Deprecated or obsolete code.</p>
<p>Diagnostics with this tag are rendered with a strike through.</p>
</div>
</div>

## <a name="Disposable"></a><span class="code-item" id=453>Disposable</span>

<div class="comment"><p>Represents a type which can release resources, such
as event listening or a timer.</p>
</div>

#### Static

<a name="Disposable.from"></a><span class="ts" id=455 data-target="#details-455" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">from</span><span>(</span><span>...</span><span class="ident">disposableLikes</span><span>: </span>Array&lt;{dispose: () =&gt; <span class="type-intrinsic">any</span>}&gt;<span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-455">
<div class="comment"><p>Combine many disposable-likes into one. You can use this method when having objects with
a dispose function which aren&#39;t instances of <code>Disposable</code>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span>...</span><span class="ident">disposableLikes</span><span>: </span>Array&lt;{dispose: () =&gt; <span class="type-intrinsic">any</span>}&gt;</td><td><div class="comment"><p>Objects that have at least a <code>dispose</code>-function member. Note that asynchronous
dispose-functions aren&#39;t awaited.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>Returns a new disposable which, upon dispose, will
dispose all provided disposables.</p>
</div></td></tr>
</table>
</div>
</div>

#### Constructors
