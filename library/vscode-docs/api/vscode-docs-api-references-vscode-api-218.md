---
title: "VS Code API: <a name=\"DebugAdapter\"></a><span class=\"code-item\" id=4132>DebugAdapter</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DebugAdapter\"></a><span class=\"code-item\" id=4132>DebugAdapter</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-217.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-219.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DebugAdapter"></a><span class="code-item" id=4132>DebugAdapter</span> (cont. 1).

## <a name="DebugAdapter"></a><span class="code-item" id=4132>DebugAdapter</span> (cont. 1)

<a name="DebugAdapter.handleMessage"></a><span class="ts" id=4135 data-target="#details-4135" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">handleMessage</span><span>(</span><span class="ident">message</span><span>: </span><a class="type-ref" href="#DebugProtocolMessage">DebugProtocolMessage</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4135">
<div class="comment"><p>Handle a Debug Adapter Protocol message.
Messages can be requests, responses, or events.
Results or errors are returned via onSendMessage events.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">message</span><span>: </span><a class="type-ref" href="#DebugProtocolMessage">DebugProtocolMessage</a></td><td><div class="comment"><p>A Debug Adapter Protocol message</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="DebugAdapterDescriptor"></a><span class="code-item" id=4143>DebugAdapterDescriptor</span>

<div class="comment"><p>Represents the different types of debug adapters</p>
</div>

<a name="DebugAdapterDescriptor"></a><span class="ts" id=4143 data-target="#details-4143" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">DebugAdapterDescriptor</span><span>: </span><a class="type-ref" href="#DebugAdapterExecutable">DebugAdapterExecutable</a> &#124; <a class="type-ref" href="#DebugAdapterServer">DebugAdapterServer</a> &#124; <a class="type-ref" href="#DebugAdapterNamedPipeServer">DebugAdapterNamedPipeServer</a> &#124; <a class="type-ref" href="#DebugAdapterInlineImplementation">DebugAdapterInlineImplementation</a></span>

## <a name="DebugAdapterDescriptorFactory"></a><span class="code-item" id=4144>DebugAdapterDescriptorFactory</span>

<div class="comment"><p>A debug adapter factory that creates <a href="#DebugAdapterDescriptor">debug adapter descriptors</a>.</p>
</div>

#### Methods

<a name="DebugAdapterDescriptorFactory.createDebugAdapterDescriptor"></a><span class="ts" id=4146 data-target="#details-4146" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createDebugAdapterDescriptor</span><span>(</span><span class="ident">session</span><span>: </span><a class="type-ref" href="#DebugSession">DebugSession</a>, <span class="ident">executable</span><span>: </span><a class="type-ref" href="#DebugAdapterExecutable">DebugAdapterExecutable</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#DebugAdapterDescriptor">DebugAdapterDescriptor</a>&gt;</span>
<div class="details collapse" id="details-4146">
<div class="comment"><p>&#39;createDebugAdapterDescriptor&#39; is called at the start of a debug session to provide details about the debug adapter to use.
These details must be returned as objects of type <a href="#DebugAdapterDescriptor">DebugAdapterDescriptor</a>.
Currently two types of debug adapters are supported:</p>
<ul>
<li>a debug adapter executable is specified as a command path and arguments (see <a href="#DebugAdapterExecutable">DebugAdapterExecutable</a>),</li>
<li>a debug adapter server reachable via a communication port (see <a href="#DebugAdapterServer">DebugAdapterServer</a>).
If the method is not implemented the default behavior is this:
createDebugAdapter(session: DebugSession, executable: DebugAdapterExecutable) {
   if (typeof session.configuration.debugServer === &#39;number&#39;) {
  return new DebugAdapterServer(session.configuration.debugServer);
   }
   return executable;
}</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
