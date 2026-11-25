---
title: "VS Code API: window (cont. 66)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 66)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-97.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-99.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 66).

## window (cont. 66)

<tr><td><span class="ident">task</span><span>: </span>(progress: <a class="type-ref" href="#Progress&amp;lt;T&amp;gt;">Progress</a>&lt;{increment: <span class="type-intrinsic">number</span>, message: <span class="type-intrinsic">string</span>}&gt;, token: <a class="type-ref" href="#CancellationToken">CancellationToken</a>) =&gt; <span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#R">R</a>&gt;</td><td><div class="comment"><p>A callback returning a promise. Progress state can be reported with
the provided <a href="#Progress">Progress</a>-object.</p>
<p>To report discrete progress, use <code>increment</code> to indicate how much work has been completed. Each call with
a <code>increment</code> value will be summed up and reflected as overall progress until 100% is reached (a value of
e.g. <code>10</code> accounts for <code>10%</code> of work done).
Note that currently only <code>ProgressLocation.Notification</code> is capable of showing discrete progress.</p>
<p>To monitor if the operation has been cancelled by the user, use the provided <a href="#CancellationToken">CancellationToken</a>.
Note that currently only <code>ProgressLocation.Notification</code> is supporting to show a cancel button to cancel the
long running operation.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#R">R</a>&gt;</td><td><div class="comment"><p>The thenable the task-callback returned.</p>
</div></td></tr>
</table>
</div>
</div>

## window (cont. 67)

<a name="window.withScmProgress"></a><span class="ts" id=2790 data-target="#details-2790" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">withScmProgress</span><span>&lt;</span>R<span>&gt;</span><span>(</span><span class="ident">task</span><span>: </span>(progress: <a class="type-ref" href="#Progress&amp;lt;T&amp;gt;">Progress</a>&lt;<span class="type-intrinsic">number</span>&gt;) =&gt; <span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#R">R</a>&gt;<span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#R">R</a>&gt;</span>
<div class="details collapse" id="details-2790">
<div class="comment"><p>Show progress in the Source Control viewlet while running the given callback and while
its returned promise isn&#39;t resolve or rejected.</p>
<ul>
<li><em>deprecated</em> - Use <code>withProgress</code> instead.</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">task</span><span>: </span>(progress: <a class="type-ref" href="#Progress&amp;lt;T&amp;gt;">Progress</a>&lt;<span class="type-intrinsic">number</span>&gt;) =&gt; <span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#R">R</a>&gt;</td><td><div class="comment"><p>A callback returning a promise. Progress increments can be reported with
the provided <a href="#Progress">Progress</a>-object.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#R">R</a>&gt;</td><td><div class="comment"><p>The thenable the task did return.</p>
</div></td></tr>
</table>
</div>
</div>
