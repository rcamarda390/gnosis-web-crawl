---
title: "VS Code API: <a name=\"LogOutputChannel\"></a><span class=\"code-item\" id=1862>LogOutputChannel</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LogOutputChannel\"></a><span class=\"code-item\" id=1862>LogOutputChannel</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-394.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-396.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LogOutputChannel"></a><span class="code-item" id=1862>LogOutputChannel</span> (cont. 2).

## <a name="LogOutputChannel"></a><span class="code-item" id=1862>LogOutputChannel</span> (cont. 2)

<a name="LogOutputChannel.appendLine"></a><span class="ts" id=1890 data-target="#details-1890" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">appendLine</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1890">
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

<a name="LogOutputChannel.clear"></a><span class="ts" id=1896 data-target="#details-1896" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">clear</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1896">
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

## <a name="LogOutputChannel"></a><span class="code-item" id=1862>LogOutputChannel</span> (cont. 3)

<a name="LogOutputChannel.debug"></a><span class="ts" id=1870 data-target="#details-1870" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">debug</span><span>(</span><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span>, <span>...</span><span class="ident">args</span><span>: </span><span class="type-intrinsic">any</span>[]<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1870">
<div class="comment"><p>Outputs the given debug message to the channel.</p>
<p>The message is only logged if the channel is configured to display <a href="#LogLevel.Debug">debug</a> log level or lower.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>debug message to log</p>
</div></td></tr>
<tr><td><span>...</span><span class="ident">args</span><span>: </span><span class="type-intrinsic">any</span>[]</td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="LogOutputChannel"></a><span class="code-item" id=1862>LogOutputChannel</span> (cont. 4)

<a name="LogOutputChannel.dispose"></a><span class="ts" id=1906 data-target="#details-1906" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1906">
<div class="comment"><p>Dispose and free associated resources.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
