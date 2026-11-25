---
title: "VS Code API: <a name=\"LogOutputChannel\"></a><span class=\"code-item\" id=1862>LogOutputChannel</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LogOutputChannel\"></a><span class=\"code-item\" id=1862>LogOutputChannel</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-395.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-397.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LogOutputChannel"></a><span class="code-item" id=1862>LogOutputChannel</span> (cont. 5).

## <a name="LogOutputChannel"></a><span class="code-item" id=1862>LogOutputChannel</span> (cont. 5)

<a name="LogOutputChannel.error"></a><span class="ts" id=1882 data-target="#details-1882" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">error</span><span>(</span><span class="ident">error</span><span>: </span><span class="type-intrinsic">string</span> &#124; <span class="type-ref-ts">Error</span>, <span>...</span><span class="ident">args</span><span>: </span><span class="type-intrinsic">any</span>[]<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1882">
<div class="comment"><p>Outputs the given error or error message to the channel.</p>
<p>The message is only logged if the channel is configured to display <a href="#LogLevel.Error">error</a> log level or lower.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">error</span><span>: </span><span class="type-intrinsic">string</span> &#124; <span class="type-ref-ts">Error</span></td><td><div class="comment"><p>Error or error message to log</p>
</div></td></tr>
<tr><td><span>...</span><span class="ident">args</span><span>: </span><span class="type-intrinsic">any</span>[]</td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="LogOutputChannel"></a><span class="code-item" id=1862>LogOutputChannel</span> (cont. 6)

<a name="LogOutputChannel.hide"></a><span class="ts" id=1904 data-target="#details-1904" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">hide</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1904">
<div class="comment"><p>Hide this channel from the UI.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="LogOutputChannel"></a><span class="code-item" id=1862>LogOutputChannel</span> (cont. 7)

<a name="LogOutputChannel.info"></a><span class="ts" id=1874 data-target="#details-1874" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">info</span><span>(</span><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span>, <span>...</span><span class="ident">args</span><span>: </span><span class="type-intrinsic">any</span>[]<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1874">
<div class="comment"><p>Outputs the given information message to the channel.</p>
<p>The message is only logged if the channel is configured to display <a href="#LogLevel.Info">info</a> log level or lower.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>info message to log</p>
</div></td></tr>
<tr><td><span>...</span><span class="ident">args</span><span>: </span><span class="type-intrinsic">any</span>[]</td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
