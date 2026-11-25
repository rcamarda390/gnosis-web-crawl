---
title: "VS Code API: <a name=\"LogOutputChannel\"></a><span class=\"code-item\" id=1862>LogOutputChannel</span> (cont. 11)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LogOutputChannel\"></a><span class=\"code-item\" id=1862>LogOutputChannel</span> (cont. 11)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-397.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-399.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LogOutputChannel"></a><span class="code-item" id=1862>LogOutputChannel</span> (cont. 11).

## <a name="LogOutputChannel"></a><span class="code-item" id=1862>LogOutputChannel</span> (cont. 11)

<a name="LogOutputChannel.trace"></a><span class="ts" id=1866 data-target="#details-1866" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">trace</span><span>(</span><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span>, <span>...</span><span class="ident">args</span><span>: </span><span class="type-intrinsic">any</span>[]<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1866">
<div class="comment"><p>Outputs the given trace message to the channel. Use this method to log verbose information.</p>
<p>The message is only logged if the channel is configured to display <a href="#LogLevel.Trace">trace</a> log level.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>trace message to log</p>
</div></td></tr>
<tr><td><span>...</span><span class="ident">args</span><span>: </span><span class="type-intrinsic">any</span>[]</td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="LogOutputChannel"></a><span class="code-item" id=1862>LogOutputChannel</span> (cont. 12)

<a name="LogOutputChannel.warn"></a><span class="ts" id=1878 data-target="#details-1878" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">warn</span><span>(</span><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span>, <span>...</span><span class="ident">args</span><span>: </span><span class="type-intrinsic">any</span>[]<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1878">
<div class="comment"><p>Outputs the given warning message to the channel.</p>
<p>The message is only logged if the channel is configured to display <a href="#LogLevel.Warning">warning</a> log level or lower.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>warning message to log</p>
</div></td></tr>
<tr><td><span>...</span><span class="ident">args</span><span>: </span><span class="type-intrinsic">any</span>[]</td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="MarkdownString"></a><span class="code-item" id=700>MarkdownString</span>

<div class="comment"><p>Human-readable text that supports formatting via the <a href="https://commonmark.org">markdown syntax</a>.</p>
<p>Rendering of <a href="#ThemeIcon">theme icons</a> via the <code>$(&lt;name&gt;)</code>-syntax is supported
when the <a href="#MarkdownString.supportThemeIcons">supportThemeIcons</a> is set to <code>true</code>.</p>
<p>Rendering of embedded html is supported when <a href="#MarkdownString.supportHtml">supportHtml</a> is set to <code>true</code>.</p>
</div>

#### Constructors
