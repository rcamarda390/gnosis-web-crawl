---
title: "VS Code API: <a name=\"DebugSessionCustomEvent\"></a><span class=\"code-item\" id=4086>DebugSessionCustomEvent</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DebugSessionCustomEvent\"></a><span class=\"code-item\" id=4086>DebugSessionCustomEvent</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-231.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-233.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DebugSessionCustomEvent"></a><span class="code-item" id=4086>DebugSessionCustomEvent</span>.

## <a name="DebugSessionCustomEvent"></a><span class="code-item" id=4086>DebugSessionCustomEvent</span>

<div class="comment"><p>A custom Debug Adapter Protocol event received from a <a href="#DebugSession">debug session</a>.</p>
</div>

#### Properties

<a name="DebugSessionCustomEvent.body"></a><span class="ts" id=4089 data-target="#details-4089" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">body</span><span>: </span><span class="type-intrinsic">any</span></span>
<div class="details collapse" id="details-4089">
<div class="comment"><p>Event specific information.</p>
</div>
</div>

<a name="DebugSessionCustomEvent.event"></a><span class="ts" id=4088 data-target="#details-4088" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">event</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4088">
<div class="comment"><p>Type of event.</p>
</div>
</div>

<a name="DebugSessionCustomEvent.session"></a><span class="ts" id=4087 data-target="#details-4087" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">session</span><span>: </span><a class="type-ref" href="#DebugSession">DebugSession</a></span>
<div class="details collapse" id="details-4087">
<div class="comment"><p>The <a href="#DebugSession">debug session</a> for which the custom event was received.</p>
</div>
</div>

## <a name="DebugSessionOptions"></a><span class="code-item" id=4225>DebugSessionOptions</span>

<div class="comment"><p>Options for <a href="#debug.startDebugging">starting a debug session</a>.</p>
</div>

#### Properties

<a name="DebugSessionOptions.compact"></a><span class="ts" id=4230 data-target="#details-4230" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">compact</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4230">
<div class="comment"><p>Controls if the debug session&#39;s parent session is shown in the CALL STACK view even if it has only a single child.
By default, the debug session will never hide its parent.
If compact is true, debug sessions with a single child are hidden in the CALL STACK view to make the tree more compact.</p>
</div>
</div>

<a name="DebugSessionOptions.consoleMode"></a><span class="ts" id=4228 data-target="#details-4228" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">consoleMode</span><span>?</span><span>: </span><a class="type-ref" href="#DebugConsoleMode">DebugConsoleMode</a></span>
<div class="details collapse" id="details-4228">
<div class="comment"><p>Controls whether this session should have a separate debug console or share it
with the parent session. Has no effect for sessions which do not have a parent session.
Defaults to Separate.</p>
</div>
</div>
