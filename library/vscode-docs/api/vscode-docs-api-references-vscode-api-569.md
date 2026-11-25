---
title: "VS Code API: <a name=\"TelemetrySender\"></a><span class=\"code-item\" id=4815>TelemetrySender</span> (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TelemetrySender\"></a><span class=\"code-item\" id=4815>TelemetrySender</span> (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-568.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-570.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TelemetrySender"></a><span class="code-item" id=4815>TelemetrySender</span> (cont. 4).

## <a name="TelemetrySender"></a><span class="code-item" id=4815>TelemetrySender</span> (cont. 4)

<a name="TelemetrySender.sendEventData"></a><span class="ts" id=4817 data-target="#details-4817" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">sendEventData</span><span>(</span><span class="ident">eventName</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">data</span><span>?</span><span>: </span><span class="type-ref-ts">Record</span>&lt;<span class="type-intrinsic">string</span>, <span class="type-intrinsic">any</span>&gt;<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4817">
<div class="comment"><p>Function to send event data without a stacktrace. Used within a <a href="#TelemetryLogger">TelemetryLogger</a></p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">eventName</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The name of the event which you are logging</p>
</div></td></tr>
<tr><td><span class="ident">data</span><span>?</span><span>: </span><span class="type-ref-ts">Record</span>&lt;<span class="type-intrinsic">string</span>, <span class="type-intrinsic">any</span>&gt;</td><td><div class="comment"><p>A serializable key value pair that is being logged</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TelemetryTrustedValue"></a><span class="code-item" id=4791>TelemetryTrustedValue&lt;T&gt;</span>

<div class="comment"><p>A special value wrapper denoting a value that is safe to not clean.
This is to be used when you can guarantee no identifiable information is contained in the value and the cleaning is improperly redacting it.</p>
</div>

#### Constructors

<a name="TelemetryTrustedValue.TelemetryTrustedValue"></a><span class="ts" id=4794 data-target="#details-4794" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TelemetryTrustedValue</span><span>&lt;</span>T<span>&gt;</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-ref">T</span><span>)</span><span>: </span><a class="type-ref" href="#TelemetryTrustedValue&amp;lt;T&amp;gt;">TelemetryTrustedValue</a>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-4794">
<div class="comment"><p>Creates a new telemetry trusted value.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>A value to trust</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TelemetryTrustedValue&amp;lt;T&amp;gt;">TelemetryTrustedValue</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="TelemetryTrustedValue.value"></a><span class="ts" id=4797 data-target="#details-4797" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><span class="type-ref">T</span></span>
<div class="details collapse" id="details-4797">
<div class="comment"><p>The value that is trusted to not contain PII.</p>
</div>
</div>
