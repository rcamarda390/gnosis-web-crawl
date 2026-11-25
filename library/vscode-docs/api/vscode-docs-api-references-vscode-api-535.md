---
title: "VS Code API: <a name=\"SourceControlResourceState\"></a><span class=\"code-item\" id=4027>SourceControlResourceState</span> "
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SourceControlResourceState\"></a><span class=\"code-item\" id=4027>SourceControlResourceState</span> ."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-534.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-536.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SourceControlResourceState"></a><span class="code-item" id=4027>SourceControlResourceState</span> .

## <a name="SourceControlResourceState"></a><span class="code-item" id=4027>SourceControlResourceState</span> (cont. 2)

<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">        "when"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">"scmResourceState == diffable"</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">      }</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">    ]</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">  }</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">}</span></span></code></pre>
<p>This will show action <code>extension.diff</code> only for resources with <code>contextValue</code> is <code>diffable</code>.</p>
</div>
</div>

<a name="SourceControlResourceState.decorations"></a><span class="ts" id=4030 data-target="#details-4030" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">decorations</span><span>?</span><span>: </span><a class="type-ref" href="#SourceControlResourceDecorations">SourceControlResourceDecorations</a></span>
<div class="details collapse" id="details-4030">
<div class="comment"><p>The <a href="#SourceControlResourceDecorations">decorations</a> for this source control
resource state.</p>
</div>
</div>

<a name="SourceControlResourceState.resourceUri"></a><span class="ts" id=4028 data-target="#details-4028" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resourceUri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-4028">
<div class="comment"><p>The <a href="#Uri">Uri</a> of the underlying resource inside the workspace.</p>
</div>
</div>

## <a name="SourceControlResourceThemableDecorations"></a><span class="code-item" id=4018>SourceControlResourceThemableDecorations</span>

<div class="comment"><p>The theme-aware decorations for a
<a href="#SourceControlResourceState">source control resource state</a>.</p>
</div>

#### Properties

<a name="SourceControlResourceThemableDecorations.iconPath"></a><span class="ts" id=4019 data-target="#details-4019" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">iconPath</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#Uri">Uri</a> &#124; <a class="type-ref" href="#ThemeIcon">ThemeIcon</a></span>
<div class="details collapse" id="details-4019">
<div class="comment"><p>The icon path for a specific
<a href="#SourceControlResourceState">source control resource state</a>.</p>
</div>
</div>

## <a name="StatementCoverage"></a><span class="code-item" id=4687>StatementCoverage</span>

<div class="comment"><p>Contains coverage information for a single statement or line.</p>
</div>

#### Constructors
