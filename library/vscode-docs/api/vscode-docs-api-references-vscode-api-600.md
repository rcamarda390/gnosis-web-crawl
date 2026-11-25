---
title: "VS Code API: <a name=\"TerminalState\"></a><span class=\"code-item\" id=1961>TerminalState</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TerminalState\"></a><span class=\"code-item\" id=1961>TerminalState</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-599.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-601.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TerminalState"></a><span class="code-item" id=1961>TerminalState</span> (cont. 1).

## <a name="TerminalState"></a><span class="code-item" id=1961>TerminalState</span> (cont. 1)

<a name="TerminalState.shell"></a><span class="ts" id=1963 data-target="#details-1963" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">shell</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1963">
<div class="comment"><p>The detected shell type of the <a href="#Terminal">Terminal</a>. This will be <code>undefined</code> when there is
not a clear signal as to what the shell is, or the shell is not supported yet. This
value should change to the shell type of a sub-shell when launched (for example, running
<code>bash</code> inside <code>zsh</code>).</p>
<p>Note that the possible values are currently defined as any of the following:
&#39;bash&#39;, &#39;cmd&#39;, &#39;csh&#39;, &#39;fish&#39;, &#39;gitbash&#39;, &#39;julia&#39;, &#39;ksh&#39;, &#39;node&#39;, &#39;nu&#39;, &#39;pwsh&#39;, &#39;python&#39;,
&#39;sh&#39;, &#39;wsl&#39;, &#39;xonsh&#39;, &#39;zsh&#39;.</p>
</div>
</div>

## <a name="TestController"></a><span class="code-item" id=4514>TestController</span>

<div class="comment"><p>Entry point to discover and execute tests. It contains <a href="#TestController.items">TestController.items</a> which
are used to populate the editor UI, and is associated with
<a href="#TestController.createRunProfile">run profiles</a> to allow
for tests to be executed.</p>
</div>

#### Properties

<a name="TestController.id"></a><span class="ts" id=4515 data-target="#details-4515" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4515">
<div class="comment"><p>The id of the controller passed in <a href="#tests.createTestController">tests.createTestController</a>.
This must be globally unique.</p>
</div>
</div>

<a name="TestController.items"></a><span class="ts" id=4517 data-target="#details-4517" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">items</span><span>: </span><a class="type-ref" href="#TestItemCollection">TestItemCollection</a></span>
<div class="details collapse" id="details-4517">
<div class="comment"><p>A collection of &quot;top-level&quot; <a href="#TestItem">TestItem</a> instances, which can in
turn have their own <a href="#TestItem.children">children</a> to form the
&quot;test tree.&quot;</p>
<p>The extension controls when to add tests. For example, extensions should
add tests for a file when <a href="#workspace.onDidOpenTextDocument">workspace.onDidOpenTextDocument</a>
fires in order for decorations for tests within a file to be visible.</p>
<p>However, the editor may sometimes explicitly request children using the
<a href="#TestController.resolveHandler">resolveHandler</a> See the documentation on that method for more details.</p>
</div>
</div>
