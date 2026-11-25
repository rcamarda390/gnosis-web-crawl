---
title: "VS Code API: workspace (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-99.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-101.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 2).

## workspace (cont. 2)

<a name="workspace.rootPath"></a><span class="ts" id=3513 data-target="#details-3513" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">rootPath</span><span>: </span><span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">undefined</span></span>
<div class="details collapse" id="details-3513">
<div class="comment"><p>The uri of the first entry of <a href="#workspace.workspaceFolders">workspaceFolders</a>
as <code>string</code>. <code>undefined</code> if there is no first entry.</p>
<p>Refer to <a href="https://code.visualstudio.com/docs/editor/workspaces">https://code.visualstudio.com/docs/editor/workspaces</a> for more information
on workspaces.</p>
<ul>
<li><em>deprecated</em> - Use <a href="#workspace.workspaceFolders">workspaceFolders</a> instead.</li>
</ul>
</div>
</div>

<a name="workspace.textDocuments"></a><span class="ts" id=3518 data-target="#details-3518" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">textDocuments</span><span>: </span>readonly <a class="type-ref" href="#TextDocument">TextDocument</a>[]</span>
<div class="details collapse" id="details-3518">
<div class="comment"><p>All text documents currently known to the editor.</p>
</div>
</div>

## workspace (cont. 3)

<a name="workspace.workspaceFile"></a><span class="ts" id=3516 data-target="#details-3516" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">workspaceFile</span><span>: </span><a class="type-ref" href="#Uri">Uri</a> &#124; <span class="type-intrinsic">undefined</span></span>
<div class="details collapse" id="details-3516">
<div class="comment"><p>The location of the workspace file, for example:</p>
<p><code>file:///Users/name/Development/myProject.code-workspace</code></p>
<p>or</p>
<p><code>untitled:1555503116870</code></p>
<p>for a workspace that is untitled and not yet saved.</p>
<p>Depending on the workspace that is opened, the value will be:</p>
<ul>
<li><code>undefined</code> when no workspace is opened</li>
<li>the path of the workspace file as <code>Uri</code> otherwise. if the workspace
is untitled, the returned URI will use the <code>untitled:</code> scheme</li>
</ul>
<p>The location can e.g. be used with the <code>vscode.openFolder</code> command to
open the workspace again after it has been closed.</p>
<p><strong>Example:</strong></p>

## workspace (cont. 4)

<pre class="shiki" data-lang="typescript" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">commands</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">executeCommand</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'vscode.openFolder'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">uriOfWorkspace</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">);</span></span>
<span class="line"></span></code></pre>
<p>Refer to <a href="https://code.visualstudio.com/docs/editor/workspaces">https://code.visualstudio.com/docs/editor/workspaces</a> for more information on
the concept of workspaces.</p>
<p><strong>Note:</strong> it is not advised to use <code>workspace.workspaceFile</code> to write
configuration data into the file. You can use <code>workspace.getConfiguration().update()</code>
for that purpose which will work both when a single folder is opened as
well as an untitled or saved workspace.</p>
</div>
</div>
