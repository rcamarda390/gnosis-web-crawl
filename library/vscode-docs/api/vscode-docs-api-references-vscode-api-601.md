---
title: "VS Code API: <a name=\"TestController\"></a><span class=\"code-item\" id=4514>TestController</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestController\"></a><span class=\"code-item\" id=4514>TestController</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-600.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-602.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestController"></a><span class="code-item" id=4514>TestController</span> (cont. 1).

## <a name="TestController"></a><span class="code-item" id=4514>TestController</span> (cont. 1)

<a name="TestController.label"></a><span class="ts" id=4516 data-target="#details-4516" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4516">
<div class="comment"><p>Human-readable label for the test controller.</p>
</div>
</div>

<a name="TestController.refreshHandler"></a><span class="ts" id=4534 data-target="#details-4534" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">refreshHandler</span><span>: </span>(token: <a class="type-ref" href="#CancellationToken">CancellationToken</a>) =&gt; <span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-4534">
<div class="comment"><p>If this method is present, a refresh button will be present in the
UI, and this method will be invoked when it&#39;s clicked. When called,
the extension should scan the workspace for any new, changed, or
removed tests.</p>
<p>It&#39;s recommended that extensions try to update tests in realtime, using
a <a href="#FileSystemWatcher">FileSystemWatcher</a> for example, and use this method as a fallback.</p>
</div>
<div class="comment"></div>
<div class="signature variable-declaration-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"><p>A thenable that resolves when tests have been refreshed.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="TestController"></a><span class="code-item" id=4514>TestController</span> (cont. 2)

<a name="TestController.resolveHandler"></a><span class="ts" id=4530 data-target="#details-4530" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resolveHandler</span><span>?</span><span>: </span>(item: <a class="type-ref" href="#TestItem">TestItem</a>) =&gt; <span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-4530">
<div class="comment"><p>A function provided by the extension that the editor may call to request
children of a test item, if the <a href="#TestItem.canResolveChildren">TestItem.canResolveChildren</a> is
<code>true</code>. When called, the item should discover children and call
<a href="#TestController.createTestItem">TestController.createTestItem</a> as children are discovered.</p>
<p>Generally the extension manages the lifecycle of test items, but under
certain conditions the editor may request the children of a specific
item to be loaded. For example, if the user requests to re-run tests
after reloading the editor, the editor may need to call this method
to resolve the previously-run tests.</p>
<p>The item in the explorer will automatically be marked as &quot;busy&quot; until
the function returns or the returned thenable resolves.</p>
</div>
<div class="comment"></div>
<div class="signature variable-declaration-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">item</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a></td><td><div class="comment"><p>An unresolved test item for which children are being
requested, or <code>undefined</code> to resolve the controller&#39;s initial <a href="#TestController.items">items</a>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
