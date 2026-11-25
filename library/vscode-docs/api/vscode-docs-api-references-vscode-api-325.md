---
title: "VS Code API: <a name=\"FileWillRenameEvent\"></a><span class=\"code-item\" id=3322>FileWillRenameEvent</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileWillRenameEvent\"></a><span class=\"code-item\" id=3322>FileWillRenameEvent</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-324.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-326.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileWillRenameEvent"></a><span class="code-item" id=3322>FileWillRenameEvent</span> (cont. 1).

## <a name="FileWillRenameEvent"></a><span class="code-item" id=3322>FileWillRenameEvent</span> (cont. 1)

<a name="FileWillRenameEvent.waitUntil"></a><span class="ts" id=3329 data-target="#details-3329" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">waitUntil</span><span>(</span><span class="ident">thenable</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#WorkspaceEdit">WorkspaceEdit</a>&gt;<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3329">
<div class="comment"><p>Allows to pause the event and to apply a <a href="#WorkspaceEdit">workspace edit</a>.</p>
<p><em>Note:</em> This function can only be called during event dispatch and not
in an asynchronous manner:</p>
<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">workspace</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">onWillCreateFiles</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">event</span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF"> =></span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> {</span></span>
<span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">  // async, will *throw* an error</span></span>

## <a name="FileWillRenameEvent"></a><span class="code-item" id=3322>FileWillRenameEvent</span> (cont. 2)

<span class="line"><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">  setTimeout</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(() </span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">=></span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080"> event</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">waitUntil</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">promise</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">));</span></span>
<span class="line"></span>
<span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">  // sync, OK</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">  event</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">waitUntil</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">promise</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">);</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">});</span></span>
<span class="line"></span></code></pre>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">thenable</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#WorkspaceEdit">WorkspaceEdit</a>&gt;</td><td><div class="comment"><p>A thenable that delays saving.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
