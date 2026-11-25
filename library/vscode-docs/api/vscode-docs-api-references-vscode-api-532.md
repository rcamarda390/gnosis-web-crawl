---
title: "VS Code API: <a name=\"SourceControlResourceDecorations\"></a><span class=\"code-item\" id=4020>SourceControlResourceDecorat"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SourceControlResourceDecorations\"></a><span class=\"code-item\" id=4020>SourceControlResourceDecorat."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-531.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-533.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SourceControlResourceDecorations"></a><span class="code-item" id=4020>SourceControlResourceDecorat.

## <a name="SourceControlResourceDecorations"></a><span class="code-item" id=4020>SourceControlResourceDecorations</span> (cont. 1)

<a name="SourceControlResourceDecorations.light"></a><span class="ts" id=4024 data-target="#details-4024" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">light</span><span>?</span><span>: </span><a class="type-ref" href="#SourceControlResourceThemableDecorations">SourceControlResourceThemableDecorations</a></span>
<div class="details collapse" id="details-4024">
<div class="comment"><p>The light theme decorations.</p>
</div>
</div>

<a name="SourceControlResourceDecorations.strikeThrough"></a><span class="ts" id=4021 data-target="#details-4021" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">strikeThrough</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4021">
<div class="comment"><p>Whether the <a href="#SourceControlResourceState">source control resource state</a> should
be striked-through in the UI.</p>
</div>
</div>

<a name="SourceControlResourceDecorations.tooltip"></a><span class="ts" id=4023 data-target="#details-4023" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tooltip</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4023">
<div class="comment"><p>The title for a specific
<a href="#SourceControlResourceState">source control resource state</a>.</p>
</div>
</div>

## <a name="SourceControlResourceGroup"></a><span class="code-item" id=4032>SourceControlResourceGroup</span>

<div class="comment"><p>A source control resource group is a collection of
<a href="#SourceControlResourceState">source control resource states</a>.</p>
</div>

#### Properties

## <a name="SourceControlResourceGroup"></a><span class="code-item" id=4032>SourceControlResourceGroup</span> (cont. 1)

<a name="SourceControlResourceGroup.contextValue"></a><span class="ts" id=4036 data-target="#details-4036" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">contextValue</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4036">
<div class="comment"><p>Context value of the resource group. This can be used to contribute resource group specific actions.
For example, if a resource group is given a context value of <code>exportable</code>, when contributing actions to <code>scm/resourceGroup/context</code>
using <code>menus</code> extension point, you can specify context value for key <code>scmResourceGroupState</code> in <code>when</code> expressions, like <code>scmResourceGroupState == exportable</code>.</p>
<pre class="shiki" data-lang="json" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">"contributes"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: {</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">  "menus"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: {</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">    "scm/resourceGroup/context"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: [</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">      {</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">        "command"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">"extension.export"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">,</span></span>
