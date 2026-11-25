---
title: "VS Code API: <a name=\"DebugSession\"></a><span class=\"code-item\" id=4072>DebugSession</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DebugSession\"></a><span class=\"code-item\" id=4072>DebugSession</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-229.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-231.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DebugSession"></a><span class="code-item" id=4072>DebugSession</span>.

## <a name="DebugSession"></a><span class="code-item" id=4072>DebugSession</span>

<div class="comment"><p>A debug session.</p>
</div>

#### Properties

<a name="DebugSession.configuration"></a><span class="ts" id=4078 data-target="#details-4078" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">configuration</span><span>: </span><a class="type-ref" href="#DebugConfiguration">DebugConfiguration</a></span>
<div class="details collapse" id="details-4078">
<div class="comment"><p>The &quot;resolved&quot; <a href="#DebugConfiguration">debug configuration</a> of this session.
&quot;Resolved&quot; means that</p>
<ul>
<li>all variables have been substituted and</li>
<li>platform specific attribute sections have been &quot;flattened&quot; for the matching platform and removed for non-matching platforms.</li>
</ul>
</div>
</div>

<a name="DebugSession.id"></a><span class="ts" id=4073 data-target="#details-4073" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4073">
<div class="comment"><p>The unique ID of this debug session.</p>
</div>
</div>

<a name="DebugSession.name"></a><span class="ts" id=4076 data-target="#details-4076" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4076">
<div class="comment"><p>The debug session&#39;s name is initially taken from the <a href="#DebugConfiguration">debug configuration</a>.
Any changes will be properly reflected in the UI.</p>
</div>
</div>

## <a name="DebugSession"></a><span class="code-item" id=4072>DebugSession</span> (cont. 1)

<a name="DebugSession.parentSession"></a><span class="ts" id=4075 data-target="#details-4075" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">parentSession</span><span>?</span><span>: </span><a class="type-ref" href="#DebugSession">DebugSession</a></span>
<div class="details collapse" id="details-4075">
<div class="comment"><p>The parent session of this debug session, if it was created as a child.</p>
<p><em>See also</em>
DebugSessionOptions.parentSession</p>
</div>
</div>

<a name="DebugSession.type"></a><span class="ts" id=4074 data-target="#details-4074" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">type</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4074">
<div class="comment"><p>The debug session&#39;s type from the <a href="#DebugConfiguration">debug configuration</a>.</p>
</div>
</div>

<a name="DebugSession.workspaceFolder"></a><span class="ts" id=4077 data-target="#details-4077" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">workspaceFolder</span><span>: </span><a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a></span>
<div class="details collapse" id="details-4077">
<div class="comment"><p>The workspace folder of this session or <code>undefined</code> for a folderless setup.</p>
</div>
</div>

#### Methods
