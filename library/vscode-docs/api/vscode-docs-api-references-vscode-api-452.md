---
title: "VS Code API: <a name=\"OutputChannel\"></a><span class=\"code-item\" id=1839>OutputChannel</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"OutputChannel\"></a><span class=\"code-item\" id=1839>OutputChannel</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-451.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-453.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="OutputChannel"></a><span class="code-item" id=1839>OutputChannel</span>.

## <a name="OutputChannel"></a><span class="code-item" id=1839>OutputChannel</span>

<div class="comment"><p>An output channel is a container for readonly textual information.</p>
<p>To get an instance of an <code>OutputChannel</code> use
<a href="#window.createOutputChannel">createOutputChannel</a>.</p>
</div>

#### Properties

<a name="OutputChannel.name"></a><span class="ts" id=1840 data-target="#details-1840" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1840">
<div class="comment"><p>The human-readable name of this output channel.</p>
</div>
</div>

#### Methods

<a name="OutputChannel.append"></a><span class="ts" id=1842 data-target="#details-1842" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">append</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1842">
<div class="comment"><p>Append the given value to the channel.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A string, falsy values will not be printed.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="OutputChannel"></a><span class="code-item" id=1839>OutputChannel</span> (cont. 1)

<a name="OutputChannel.appendLine"></a><span class="ts" id=1845 data-target="#details-1845" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">appendLine</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1845">
<div class="comment"><p>Append the given value and a line feed character
to the channel.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A string, falsy values will be printed.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

<a name="OutputChannel.clear"></a><span class="ts" id=1851 data-target="#details-1851" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">clear</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1851">
<div class="comment"><p>Removes all output from the channel.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
