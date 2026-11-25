---
title: "VS Code API: <a name=\"LogLevel\"></a><span class=\"code-item\" id=2575>LogLevel</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LogLevel\"></a><span class=\"code-item\" id=2575>LogLevel</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-393.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-395.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LogLevel"></a><span class="code-item" id=2575>LogLevel</span> (cont. 1).

## <a name="LogLevel"></a><span class="code-item" id=2575>LogLevel</span> (cont. 1)

<a name="LogLevel.Warning"></a><span class="ts" id=2580 data-target="#details-2580" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Warning</span><span>: </span><span class="type-literal">4</span></span>
<div class="details collapse" id="details-2580">
<div class="comment"><p>Messages with warning and higher log level are logged with this level.</p>
</div>
</div>

<a name="LogLevel.Error"></a><span class="ts" id=2581 data-target="#details-2581" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Error</span><span>: </span><span class="type-literal">5</span></span>
<div class="details collapse" id="details-2581">
<div class="comment"><p>Only error messages are logged with this level.</p>
</div>
</div>

## <a name="LogOutputChannel"></a><span class="code-item" id=1862>LogOutputChannel</span>

<div class="comment"><p>A channel for containing log output.</p>
<p>To get an instance of a <code>LogOutputChannel</code> use
<a href="#window.createOutputChannel">createOutputChannel</a>.</p>
</div>

#### Events

<a name="LogOutputChannel.onDidChangeLogLevel"></a><span class="ts" id=1864 data-target="#details-1864" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeLogLevel</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#LogLevel">LogLevel</a>&gt;</span>
<div class="details collapse" id="details-1864">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the log level of the channel changes.</p>
</div>
</div>

#### Properties

<a name="LogOutputChannel.logLevel"></a><span class="ts" id=1863 data-target="#details-1863" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">logLevel</span><span>: </span><a class="type-ref" href="#LogLevel">LogLevel</a></span>
<div class="details collapse" id="details-1863">
<div class="comment"><p>The current log level of the channel. Defaults to <a href="#env.logLevel">editor log level</a>.</p>
</div>
</div>

<a name="LogOutputChannel.name"></a><span class="ts" id=1885 data-target="#details-1885" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1885">
<div class="comment"><p>The human-readable name of this output channel.</p>
</div>
</div>

#### Methods

## <a name="LogOutputChannel"></a><span class="code-item" id=1862>LogOutputChannel</span> (cont. 1)

<a name="LogOutputChannel.append"></a><span class="ts" id=1887 data-target="#details-1887" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">append</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1887">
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
