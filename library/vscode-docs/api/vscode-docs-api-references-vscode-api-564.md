---
title: "VS Code API: <a name=\"TelemetryLogger\"></a><span class=\"code-item\" id=4798>TelemetryLogger</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TelemetryLogger\"></a><span class=\"code-item\" id=4798>TelemetryLogger</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-563.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-565.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TelemetryLogger"></a><span class="code-item" id=4798>TelemetryLogger</span>.

## <a name="TelemetryLogger"></a><span class="code-item" id=4798>TelemetryLogger</span>

<div class="comment"><p>A telemetry logger which can be used by extensions to log usage and error telemetry.</p>
<p>A logger wraps around an <a href="#TelemetrySender">sender</a> but it guarantees that</p>
<ul>
<li>user settings to disable or tweak telemetry are respected, and that</li>
<li>potential sensitive data is removed</li>
</ul>
<p>It also enables an &quot;echo UI&quot; that prints whatever data is send and it allows the editor
to forward unhandled errors to the respective extensions.</p>
<p>To get an instance of a <code>TelemetryLogger</code>, use
<a href="#env.createTelemetryLogger"><code>createTelemetryLogger</code></a>.</p>
</div>

#### Events

<a name="TelemetryLogger.onDidChangeEnableStates"></a><span class="ts" id=4799 data-target="#details-4799" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeEnableStates</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TelemetryLogger">TelemetryLogger</a>&gt;</span>
<div class="details collapse" id="details-4799">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the enablement state of usage or error telemetry changes.</p>
</div>
</div>

#### Properties

<a name="TelemetryLogger.isErrorsEnabled"></a><span class="ts" id=4801 data-target="#details-4801" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isErrorsEnabled</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4801">
<div class="comment"><p>Whether or not error telemetry is enabled for this logger.</p>
</div>
</div>

## <a name="TelemetryLogger"></a><span class="code-item" id=4798>TelemetryLogger</span> (cont. 1)

<a name="TelemetryLogger.isUsageEnabled"></a><span class="ts" id=4800 data-target="#details-4800" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isUsageEnabled</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4800">
<div class="comment"><p>Whether or not usage telemetry is enabled for this logger.</p>
</div>
</div>

#### Methods

<a name="TelemetryLogger.dispose"></a><span class="ts" id=4814 data-target="#details-4814" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4814">
<div class="comment"><p>Dispose this object and free resources.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
