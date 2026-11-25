---
title: "VS Code API: <a name=\"WebviewViewResolveContext\"></a><span class=\"code-item\" id=2484>WebviewViewResolveContext&lt;T&gt;<"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WebviewViewResolveContext\"></a><span class=\"code-item\" id=2484>WebviewViewResolveContext&lt;T&gt;<."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-707.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-709.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WebviewViewResolveContext"></a><span class="code-item" id=2484>WebviewViewResolveContext&lt;T&gt;<.

## <a name="WebviewViewResolveContext"></a><span class="code-item" id=2484>WebviewViewResolveContext&lt;T&gt;</span> (cont. 2)

<span class="line"><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">setState</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">({ </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">value:</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080"> oldState</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">value</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> + </span><span style="--shiki-dark:#B5CEA8;--shiki-light:#098658">1</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> });</span></span>
<span class="line"></span></code></pre>
<p>The editor ensures that the persisted state is saved correctly when a webview is hidden and across
editor restarts.</p>
</div>
</div>

## <a name="WindowState"></a><span class="code-item" id=2638>WindowState</span>

<div class="comment"><p>Represents the state of a window.</p>
</div>

#### Properties

<a name="WindowState.active"></a><span class="ts" id=2640 data-target="#details-2640" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">active</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2640">
<div class="comment"><p>Whether the window has been interacted with recently. This will change
immediately on activity, or after a short time of user inactivity.</p>
</div>
</div>

<a name="WindowState.focused"></a><span class="ts" id=2639 data-target="#details-2639" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">focused</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2639">
<div class="comment"><p>Whether the current window is focused.</p>
</div>
</div>

## <a name="WorkspaceConfiguration"></a><span class="code-item" id=1701>WorkspaceConfiguration</span>

<div class="comment"><p>Represents the configuration. It is a merged view of</p>
<ul>
<li><em>Default Settings</em></li>
<li><em>Global (User) Settings</em></li>
<li><em>Workspace settings</em></li>
<li><em>Workspace Folder settings</em> - From one of the <a href="#workspace.workspaceFolders">Workspace Folders</a> under which requested resource belongs to.</li>
<li><em>Language settings</em> - Settings defined under requested language.</li>
</ul>
<p>The <em>effective</em> value (returned by <a href="#WorkspaceConfiguration.get">get</a>) is computed by overriding or merging the values in the following order:</p>
<ol>
<li><code>defaultValue</code> (if defined in <code>package.json</code> otherwise derived from the value&#39;s type)</li>
<li><code>globalValue</code> (if defined)</li>
<li><code>workspaceValue</code> (if defined)</li>
<li><code>workspaceFolderValue</code> (if defined)</li>
<li><code>defaultLanguageValue</code> (if defined)</li>
<li><code>globalLanguageValue</code> (if defined)</li>
<li><code>workspaceLanguageValue</code> (if defined)</li>
<li><code>workspaceFolderLanguageValue</code> (if defined)</li>
</ol>
<p><strong>Note:</strong> Only <code>object</code> value types are merged and all other value types are overridden.</p>
<p>Example 1: Overriding</p>
<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">defaultValue</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'on'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">;</span></span>
