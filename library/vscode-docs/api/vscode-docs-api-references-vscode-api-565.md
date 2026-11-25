---
title: "VS Code API: <a name=\"TelemetryLogger\"></a><span class=\"code-item\" id=4798>TelemetryLogger</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TelemetryLogger\"></a><span class=\"code-item\" id=4798>TelemetryLogger</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-564.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-566.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TelemetryLogger"></a><span class="code-item" id=4798>TelemetryLogger</span> (cont. 2).

## <a name="TelemetryLogger"></a><span class="code-item" id=4798>TelemetryLogger</span> (cont. 2)

<a name="TelemetryLogger.logError"></a><span class="ts" id=4807 data-target="#details-4807" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">logError</span><span>(</span><span class="ident">eventName</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">data</span><span>?</span><span>: </span><span class="type-ref-ts">Record</span>&lt;<span class="type-intrinsic">string</span>, <span class="type-intrinsic">any</span> &#124; <a class="type-ref" href="#TelemetryTrustedValue&amp;lt;T&amp;gt;">TelemetryTrustedValue</a>&gt;<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4807">
<div class="comment"><p>Log an error event.</p>
<p>After completing cleaning, telemetry setting checks, and data mix-in calls <code>TelemetrySender.sendEventData</code> to log the event. Differs from <code>logUsage</code> in that it will log the event if the telemetry setting is Error+.
Automatically supports echoing to extension telemetry output channel.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">eventName</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The event name to log</p>
</div></td></tr>
<tr><td><span class="ident">data</span><span>?</span><span>: </span><span class="type-ref-ts">Record</span>&lt;<span class="type-intrinsic">string</span>, <span class="type-intrinsic">any</span> &#124; <a class="type-ref" href="#TelemetryTrustedValue&amp;lt;T&amp;gt;">TelemetryTrustedValue</a>&gt;</td><td><div class="comment"><p>The data to log</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TelemetryLogger"></a><span class="code-item" id=4798>TelemetryLogger</span> (cont. 3)

<a name="TelemetryLogger.logError"></a><span class="ts" id=4810 data-target="#details-4810" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">logError</span><span>(</span><span class="ident">error</span><span>: </span><span class="type-ref-ts">Error</span>, <span class="ident">data</span><span>?</span><span>: </span><span class="type-ref-ts">Record</span>&lt;<span class="type-intrinsic">string</span>, <span class="type-intrinsic">any</span> &#124; <a class="type-ref" href="#TelemetryTrustedValue&amp;lt;T&amp;gt;">TelemetryTrustedValue</a>&gt;<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4810">
<div class="comment"><p>Log an error event.</p>
<p>Calls <code>TelemetrySender.sendErrorData</code>. Does cleaning, telemetry checks, and data mix-in.
Automatically supports echoing to extension telemetry output channel.
Will also automatically log any exceptions thrown within the extension host process.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">error</span><span>: </span><span class="type-ref-ts">Error</span></td><td><div class="comment"><p>The error object which contains the stack trace cleaned of PII</p>
</div></td></tr>
<tr><td><span class="ident">data</span><span>?</span><span>: </span><span class="type-ref-ts">Record</span>&lt;<span class="type-intrinsic">string</span>, <span class="type-intrinsic">any</span> &#124; <a class="type-ref" href="#TelemetryTrustedValue&amp;lt;T&amp;gt;">TelemetryTrustedValue</a>&gt;</td><td><div class="comment"><p>Additional data to log alongside the stack trace</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
