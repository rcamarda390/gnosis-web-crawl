---
title: "VS Code API: <a name=\"DebugAdapterExecutable\"></a><span class=\"code-item\" id=4105>DebugAdapterExecutable</span> (cont. 2"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DebugAdapterExecutable\"></a><span class=\"code-item\" id=4105>DebugAdapterExecutable</span> (cont. 2."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-219.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-221.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DebugAdapterExecutable"></a><span class="code-item" id=4105>DebugAdapterExecutable</span> (cont. 2.

## <a name="DebugAdapterExecutable"></a><span class="code-item" id=4105>DebugAdapterExecutable</span> (cont. 2)

<a name="DebugAdapterExecutable.args"></a><span class="ts" id=4112 data-target="#details-4112" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">args</span><span>: </span><span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-4112">
<div class="comment"><p>The arguments passed to the debug adapter executable. Defaults to an empty array.</p>
</div>
</div>

<a name="DebugAdapterExecutable.command"></a><span class="ts" id=4111 data-target="#details-4111" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">command</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4111">
<div class="comment"><p>The command or path of the debug adapter executable.
A command must be either an absolute path of an executable or the name of an command to be looked up via the PATH environment variable.
The special value &#39;node&#39; will be mapped to the editor&#39;s built-in Node.js runtime.</p>
</div>
</div>

<a name="DebugAdapterExecutable.options"></a><span class="ts" id=4113 data-target="#details-4113" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#DebugAdapterExecutableOptions">DebugAdapterExecutableOptions</a></span>
<div class="details collapse" id="details-4113">
<div class="comment"><p>Optional options to be used when the debug adapter is started.
Defaults to undefined.</p>
</div>
</div>

## <a name="DebugAdapterExecutableOptions"></a><span class="code-item" id=4114>DebugAdapterExecutableOptions</span>

<div class="comment"><p>Options for a debug adapter executable.</p>
</div>

#### Properties

<a name="DebugAdapterExecutableOptions.cwd"></a><span class="ts" id=4119 data-target="#details-4119" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">cwd</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4119">
<div class="comment"><p>The current working directory for the executed debug adapter.</p>
</div>
</div>

<a name="DebugAdapterExecutableOptions.env"></a><span class="ts" id=4115 data-target="#details-4115" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">env</span><span>?</span><span>: </span></span>
<div class="details collapse" id="details-4115">
<div class="comment"><p>The additional environment of the executed program or shell. If omitted
the parent process&#39; environment is used. If provided it is merged with
the parent process&#39; environment.</p>
</div>
</div>
