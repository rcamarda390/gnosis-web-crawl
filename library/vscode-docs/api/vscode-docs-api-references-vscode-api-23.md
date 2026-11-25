---
title: "VS Code API: env (cont. 11)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: env (cont. 11)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-22.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-24.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: env (cont. 11).

## env (cont. 11)

<a name="env.createTelemetryLogger"></a><span class="ts" id=2584 data-target="#details-2584" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createTelemetryLogger</span><span>(</span><span class="ident">sender</span><span>: </span><a class="type-ref" href="#TelemetrySender">TelemetrySender</a>, <span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#TelemetryLoggerOptions">TelemetryLoggerOptions</a><span>)</span><span>: </span><a class="type-ref" href="#TelemetryLogger">TelemetryLogger</a></span>
<div class="details collapse" id="details-2584">
<div class="comment"><p>Creates a new <a href="#TelemetryLogger">telemetry logger</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">sender</span><span>: </span><a class="type-ref" href="#TelemetrySender">TelemetrySender</a></td><td><div class="comment"><p>The telemetry sender that is used by the telemetry logger.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#TelemetryLoggerOptions">TelemetryLoggerOptions</a></td><td><div class="comment"><p>Options for the telemetry logger.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TelemetryLogger">TelemetryLogger</a></td><td><div class="comment"><p>A new telemetry logger</p>
</div></td></tr>
</table>
</div>
</div>

## env (cont. 12)

<a name="env.openExternal"></a><span class="ts" id=2588 data-target="#details-2588" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">openExternal</span><span>(</span><span class="ident">target</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</span>
<div class="details collapse" id="details-2588">
<div class="comment"><p>Opens a link externally using the default application. Depending on the
used scheme this can be:</p>
<ul>
<li>a browser (<code>http:</code>, <code>https:</code>)</li>
<li>a mail client (<code>mailto:</code>)</li>
<li>VSCode itself (<code>vscode:</code> from <code>vscode.env.uriScheme</code>)</li>
</ul>
<p><em>Note</em> that <a href="#window.showTextDocument">showTextDocument</a> is the right
way to open a text document inside the editor, not this function.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">target</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri that should be opened.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</td><td><div class="comment"><p>A promise indicating if open was successful.</p>
</div></td></tr>
</table>
</div>
</div>
