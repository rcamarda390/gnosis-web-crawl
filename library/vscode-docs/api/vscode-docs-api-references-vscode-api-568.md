---
title: "VS Code API: <a name=\"TelemetrySender\"></a><span class=\"code-item\" id=4815>TelemetrySender</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TelemetrySender\"></a><span class=\"code-item\" id=4815>TelemetrySender</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-567.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-569.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TelemetrySender"></a><span class="code-item" id=4815>TelemetrySender</span> (cont. 2).

## <a name="TelemetrySender"></a><span class="code-item" id=4815>TelemetrySender</span> (cont. 2)

<a name="TelemetrySender.flush"></a><span class="ts" id=4825 data-target="#details-4825" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">flush</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-4825">
<div class="comment"><p>Optional flush function which will give this sender a chance to send any remaining events
as its <a href="#TelemetryLogger">TelemetryLogger</a> is being disposed</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TelemetrySender"></a><span class="code-item" id=4815>TelemetrySender</span> (cont. 3)

<a name="TelemetrySender.sendErrorData"></a><span class="ts" id=4821 data-target="#details-4821" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">sendErrorData</span><span>(</span><span class="ident">error</span><span>: </span><span class="type-ref-ts">Error</span>, <span class="ident">data</span><span>?</span><span>: </span><span class="type-ref-ts">Record</span>&lt;<span class="type-intrinsic">string</span>, <span class="type-intrinsic">any</span>&gt;<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4821">
<div class="comment"><p>Function to send an error. Used within a <a href="#TelemetryLogger">TelemetryLogger</a></p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">error</span><span>: </span><span class="type-ref-ts">Error</span></td><td><div class="comment"><p>The error being logged</p>
</div></td></tr>
<tr><td><span class="ident">data</span><span>?</span><span>: </span><span class="type-ref-ts">Record</span>&lt;<span class="type-intrinsic">string</span>, <span class="type-intrinsic">any</span>&gt;</td><td><div class="comment"><p>Any additional data to be collected with the exception</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
