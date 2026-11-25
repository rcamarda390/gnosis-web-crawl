---
title: "VS Code API: <a name=\"SourceControlResourceState\"></a><span class=\"code-item\" id=4027>SourceControlResourceState</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SourceControlResourceState\"></a><span class=\"code-item\" id=4027>SourceControlResourceState</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-533.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-535.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SourceControlResourceState"></a><span class="code-item" id=4027>SourceControlResourceState</span>.

## <a name="SourceControlResourceState"></a><span class="code-item" id=4027>SourceControlResourceState</span>

<div class="comment"><p>An source control resource state represents the state of an underlying workspace
resource within a certain <a href="#SourceControlResourceGroup">source control group</a>.</p>
</div>

#### Properties

<a name="SourceControlResourceState.command"></a><span class="ts" id=4029 data-target="#details-4029" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">command</span><span>?</span><span>: </span><a class="type-ref" href="#Command">Command</a></span>
<div class="details collapse" id="details-4029">
<div class="comment"><p>The <a href="#Command">Command</a> which should be run when the resource
state is open in the Source Control viewlet.</p>
</div>
</div>

## <a name="SourceControlResourceState"></a><span class="code-item" id=4027>SourceControlResourceState</span> (cont. 1)

<a name="SourceControlResourceState.contextValue"></a><span class="ts" id=4031 data-target="#details-4031" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">contextValue</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4031">
<div class="comment"><p>Context value of the resource state. This can be used to contribute resource specific actions.
For example, if a resource is given a context value as <code>diffable</code>. When contributing actions to <code>scm/resourceState/context</code>
using <code>menus</code> extension point, you can specify context value for key <code>scmResourceState</code> in <code>when</code> expressions, like <code>scmResourceState == diffable</code>.</p>
<pre class="shiki" data-lang="json" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">"contributes"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: {</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">  "menus"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: {</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">    "scm/resourceState/context"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: [</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">      {</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">        "command"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">"extension.diff"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">,</span></span>
