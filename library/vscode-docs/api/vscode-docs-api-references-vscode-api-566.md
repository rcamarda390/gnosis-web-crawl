---
title: "VS Code API: <a name=\"TelemetryLogger\"></a><span class=\"code-item\" id=4798>TelemetryLogger</span> (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TelemetryLogger\"></a><span class=\"code-item\" id=4798>TelemetryLogger</span> (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-565.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-567.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TelemetryLogger"></a><span class="code-item" id=4798>TelemetryLogger</span> (cont. 4).

## <a name="TelemetryLogger"></a><span class="code-item" id=4798>TelemetryLogger</span> (cont. 4)

<a name="TelemetryLogger.logUsage"></a><span class="ts" id=4803 data-target="#details-4803" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">logUsage</span><span>(</span><span class="ident">eventName</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">data</span><span>?</span><span>: </span><span class="type-ref-ts">Record</span>&lt;<span class="type-intrinsic">string</span>, <span class="type-intrinsic">any</span> &#124; <a class="type-ref" href="#TelemetryTrustedValue&amp;lt;T&amp;gt;">TelemetryTrustedValue</a>&gt;<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4803">
<div class="comment"><p>Log a usage event.</p>
<p>After completing cleaning, telemetry setting checks, and data mix-in calls <code>TelemetrySender.sendEventData</code> to log the event.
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

## <a name="TelemetryLoggerOptions"></a><span class="code-item" id=4826>TelemetryLoggerOptions</span>

<div class="comment"><p>Options for creating a <a href="#TelemetryLogger">TelemetryLogger</a></p>
</div>

#### Properties

<a name="TelemetryLoggerOptions.additionalCommonProperties"></a><span class="ts" id=4829 data-target="#details-4829" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">additionalCommonProperties</span><span>?</span><span>: </span><span class="type-ref-ts">Record</span>&lt;<span class="type-intrinsic">string</span>, <span class="type-intrinsic">any</span>&gt;</span>
<div class="details collapse" id="details-4829">
<div class="comment"><p>Any additional common properties which should be injected into the data object.</p>
</div>
</div>

<a name="TelemetryLoggerOptions.ignoreBuiltInCommonProperties"></a><span class="ts" id=4827 data-target="#details-4827" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ignoreBuiltInCommonProperties</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4827">
<div class="comment"><p>Whether or not you want to avoid having the built-in common properties such as os, extension name, etc injected into the data object.
Defaults to <code>false</code> if not defined.</p>
</div>
</div>

<a name="TelemetryLoggerOptions.ignoreUnhandledErrors"></a><span class="ts" id=4828 data-target="#details-4828" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ignoreUnhandledErrors</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4828">
<div class="comment"><p>Whether or not unhandled errors on the extension host caused by your extension should be logged to your sender.
Defaults to <code>false</code> if not defined.</p>
</div>
</div>
