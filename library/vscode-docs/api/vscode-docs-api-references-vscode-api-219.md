---
title: "VS Code API: <a name=\"DebugAdapterDescriptorFactory\"></a><span class=\"code-item\" id=4144>DebugAdapterDescriptorFactory</"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DebugAdapterDescriptorFactory\"></a><span class=\"code-item\" id=4144>DebugAdapterDescriptorFactory</."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-218.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-220.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DebugAdapterDescriptorFactory"></a><span class="code-item" id=4144>DebugAdapterDescriptorFactory</.

## <a name="DebugAdapterDescriptorFactory"></a><span class="code-item" id=4144>DebugAdapterDescriptorFactory</span> (cont. 1)

<tr><td><span class="ident">session</span><span>: </span><a class="type-ref" href="#DebugSession">DebugSession</a></td><td><div class="comment"><p>The <a href="#DebugSession">debug session</a> for which the debug adapter will be used.</p>
</div></td></tr>
<tr><td><span class="ident">executable</span><span>: </span><a class="type-ref" href="#DebugAdapterExecutable">DebugAdapterExecutable</a></td><td><div class="comment"><p>The debug adapter&#39;s executable information as specified in the package.json (or undefined if no such information exists).</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#DebugAdapterDescriptor">DebugAdapterDescriptor</a>&gt;</td><td><div class="comment"><p>a <a href="#DebugAdapterDescriptor">debug adapter descriptor</a> or undefined.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="DebugAdapterExecutable"></a><span class="code-item" id=4105>DebugAdapterExecutable</span>

<div class="comment"><p>Represents a debug adapter executable and optional arguments and runtime options passed to it.</p>
</div>

#### Constructors

## <a name="DebugAdapterExecutable"></a><span class="code-item" id=4105>DebugAdapterExecutable</span> (cont. 1)

<a name="DebugAdapterExecutable.DebugAdapterExecutable"></a><span class="ts" id=4107 data-target="#details-4107" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">DebugAdapterExecutable</span><span>(</span><span class="ident">command</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">args</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>[], <span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#DebugAdapterExecutableOptions">DebugAdapterExecutableOptions</a><span>)</span><span>: </span><a class="type-ref" href="#DebugAdapterExecutable">DebugAdapterExecutable</a></span>
<div class="details collapse" id="details-4107">
<div class="comment"><p>Creates a description for a debug adapter based on an executable program.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">command</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The command or executable path that implements the debug adapter.</p>
</div></td></tr>
<tr><td><span class="ident">args</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>[]</td><td><div class="comment"><p>Optional arguments to be passed to the command or executable.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#DebugAdapterExecutableOptions">DebugAdapterExecutableOptions</a></td><td><div class="comment"><p>Optional options to be used when starting the command or executable.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#DebugAdapterExecutable">DebugAdapterExecutable</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
