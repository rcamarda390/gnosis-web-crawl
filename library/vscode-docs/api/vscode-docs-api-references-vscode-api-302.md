---
title: "VS Code API: <a name=\"FileDecoration\"></a><span class=\"code-item\" id=2027>FileDecoration</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileDecoration\"></a><span class=\"code-item\" id=2027>FileDecoration</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-301.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-303.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileDecoration"></a><span class="code-item" id=2027>FileDecoration</span> (cont. 1).

## <a name="FileDecoration"></a><span class="code-item" id=2027>FileDecoration</span> (cont. 1)

<a name="FileDecoration.badge"></a><span class="ts" id=2033 data-target="#details-2033" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">badge</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2033">
<div class="comment"><p>A very short string that represents this decoration.</p>
</div>
</div>

<a name="FileDecoration.color"></a><span class="ts" id=2035 data-target="#details-2035" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">color</span><span>?</span><span>: </span><a class="type-ref" href="#ThemeColor">ThemeColor</a></span>
<div class="details collapse" id="details-2035">
<div class="comment"><p>The color of this decoration.</p>
</div>
</div>

<a name="FileDecoration.propagate"></a><span class="ts" id=2036 data-target="#details-2036" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">propagate</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2036">
<div class="comment"><p>A flag expressing that this decoration should be
propagated to its parents.</p>
</div>
</div>

<a name="FileDecoration.tooltip"></a><span class="ts" id=2034 data-target="#details-2034" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tooltip</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2034">
<div class="comment"><p>A human-readable tooltip for this decoration.</p>
</div>
</div>

## <a name="FileDecorationProvider"></a><span class="code-item" id=2037>FileDecorationProvider</span>

<div class="comment"><p>The decoration provider interfaces defines the contract between extensions and
file decorations.</p>
</div>

#### Events

<a name="FileDecorationProvider.onDidChangeFileDecorations"></a><span class="ts" id=2038 data-target="#details-2038" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeFileDecorations</span><span>?</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#Uri">Uri</a> &#124; <a class="type-ref" href="#Uri">Uri</a>[]&gt;</span>
<div class="details collapse" id="details-2038">
<div class="comment"><p>An optional event to signal that decorations for one or many files have changed.</p>
<p><em>Note</em> that this event should be used to propagate information about children.</p>
<p><em>See also</em>
<a href="#EventEmitter">EventEmitter</a></p>
</div>
</div>

#### Methods
