---
title: "VS Code API: <a name=\"DebugSessionOptions\"></a><span class=\"code-item\" id=4225>DebugSessionOptions</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DebugSessionOptions\"></a><span class=\"code-item\" id=4225>DebugSessionOptions</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-232.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-234.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DebugSessionOptions"></a><span class="code-item" id=4225>DebugSessionOptions</span> (cont. 1).

## <a name="DebugSessionOptions"></a><span class="code-item" id=4225>DebugSessionOptions</span> (cont. 1)

<a name="DebugSessionOptions.lifecycleManagedByParent"></a><span class="ts" id=4227 data-target="#details-4227" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">lifecycleManagedByParent</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4227">
<div class="comment"><p>Controls whether lifecycle requests like &#39;restart&#39; are sent to the newly created session or its parent session.
By default (if the property is false or missing), lifecycle requests are sent to the new session.
This property is ignored if the session has no parent session.</p>
</div>
</div>

<a name="DebugSessionOptions.noDebug"></a><span class="ts" id=4229 data-target="#details-4229" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">noDebug</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4229">
<div class="comment"><p>Controls whether this session should run without debugging, thus ignoring breakpoints.
When this property is not specified, the value from the parent session (if there is one) is used.</p>
</div>
</div>

<a name="DebugSessionOptions.parentSession"></a><span class="ts" id=4226 data-target="#details-4226" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">parentSession</span><span>?</span><span>: </span><a class="type-ref" href="#DebugSession">DebugSession</a></span>
<div class="details collapse" id="details-4226">
<div class="comment"><p>When specified the newly created debug session is registered as a &quot;child&quot; session of this
&quot;parent&quot; debug session.</p>
</div>
</div>

## <a name="DebugSessionOptions"></a><span class="code-item" id=4225>DebugSessionOptions</span> (cont. 2)

<a name="DebugSessionOptions.suppressDebugStatusbar"></a><span class="ts" id=4233 data-target="#details-4233" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">suppressDebugStatusbar</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4233">
<div class="comment"><p>When true, the window statusbar color will not be changed for this session.</p>
</div>
</div>

<a name="DebugSessionOptions.suppressDebugToolbar"></a><span class="ts" id=4232 data-target="#details-4232" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">suppressDebugToolbar</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4232">
<div class="comment"><p>When true, the debug toolbar will not be shown for this session.</p>
</div>
</div>

<a name="DebugSessionOptions.suppressDebugView"></a><span class="ts" id=4234 data-target="#details-4234" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">suppressDebugView</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4234">
<div class="comment"><p>When true, the debug viewlet will not be automatically revealed for this session.</p>
</div>
</div>

<a name="DebugSessionOptions.suppressSaveBeforeStart"></a><span class="ts" id=4231 data-target="#details-4231" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">suppressSaveBeforeStart</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4231">
<div class="comment"><p>When true, a save will not be triggered for open editors when starting a debug session, regardless of the value of the <code>debug.saveBeforeStart</code> setting.</p>
</div>
</div>
