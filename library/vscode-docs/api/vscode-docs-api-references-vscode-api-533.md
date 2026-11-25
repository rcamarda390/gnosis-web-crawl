---
title: "VS Code API: <a name=\"SourceControlResourceGroup\"></a><span class=\"code-item\" id=4032>SourceControlResourceGroup</span> "
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SourceControlResourceGroup\"></a><span class=\"code-item\" id=4032>SourceControlResourceGroup</span> ."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-532.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-534.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SourceControlResourceGroup"></a><span class="code-item" id=4032>SourceControlResourceGroup</span> .

## <a name="SourceControlResourceGroup"></a><span class="code-item" id=4032>SourceControlResourceGroup</span> (cont. 2)

<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">        "when"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">"scmResourceGroupState == exportable"</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">      }</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">    ]</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">  }</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">}</span></span></code></pre>
<p>This will show action <code>extension.export</code> only for resource groups with <code>contextValue</code> equal to <code>exportable</code>.</p>
</div>
</div>

<a name="SourceControlResourceGroup.hideWhenEmpty"></a><span class="ts" id=4035 data-target="#details-4035" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">hideWhenEmpty</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4035">
<div class="comment"><p>Whether this source control resource group is hidden when it contains
no <a href="#SourceControlResourceState">source control resource states</a>.</p>
</div>
</div>

<a name="SourceControlResourceGroup.id"></a><span class="ts" id=4033 data-target="#details-4033" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4033">
<div class="comment"><p>The id of this source control resource group.</p>
</div>
</div>

## <a name="SourceControlResourceGroup"></a><span class="code-item" id=4032>SourceControlResourceGroup</span> (cont. 3)

<a name="SourceControlResourceGroup.label"></a><span class="ts" id=4034 data-target="#details-4034" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4034">
<div class="comment"><p>The label of this source control resource group.</p>
</div>
</div>

<a name="SourceControlResourceGroup.resourceStates"></a><span class="ts" id=4037 data-target="#details-4037" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resourceStates</span><span>: </span><a class="type-ref" href="#SourceControlResourceState">SourceControlResourceState</a>[]</span>
<div class="details collapse" id="details-4037">
<div class="comment"><p>This group&#39;s collection of
<a href="#SourceControlResourceState">source control resource states</a>.</p>
</div>
</div>

#### Methods

<a name="SourceControlResourceGroup.dispose"></a><span class="ts" id=4039 data-target="#details-4039" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4039">
<div class="comment"><p>Dispose this source control resource group.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
