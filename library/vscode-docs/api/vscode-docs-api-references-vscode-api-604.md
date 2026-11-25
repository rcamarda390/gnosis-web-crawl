---
title: "VS Code API: <a name=\"TestController\"></a><span class=\"code-item\" id=4514>TestController</span> (cont. 8)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestController\"></a><span class=\"code-item\" id=4514>TestController</span> (cont. 8)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-603.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-605.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestController"></a><span class="code-item" id=4514>TestController</span> (cont. 8).

## <a name="TestController"></a><span class="code-item" id=4514>TestController</span> (cont. 8)

<tr><td><span class="ident">persist</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>Whether the results created by the run should be
persisted in the editor. This may be false if the results are coming from
a file already saved externally, such as a coverage information file.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TestRun">TestRun</a></td><td><div class="comment"><p>An instance of the <a href="#TestRun">TestRun</a>. It will be considered &quot;running&quot;
from the moment this method is invoked until <a href="#TestRun.end">TestRun.end</a> is called.</p>
</div></td></tr>
</table>
</div>
</div>

<a name="TestController.dispose"></a><span class="ts" id=4552 data-target="#details-4552" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4552">
<div class="comment"><p>Unregisters the test controller, disposing of its associated tests
and unpersisted results.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TestController"></a><span class="code-item" id=4514>TestController</span> (cont. 9)

<a name="TestController.invalidateTestResults"></a><span class="ts" id=4549 data-target="#details-4549" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">invalidateTestResults</span><span>(</span><span class="ident">items</span><span>?</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a> &#124; readonly <a class="type-ref" href="#TestItem">TestItem</a>[]<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4549">
<div class="comment"><p>Marks an item&#39;s results as being outdated. This is commonly called when
code or configuration changes and previous results should no longer
be considered relevant. The same logic used to mark results as outdated
may be used to drive <a href="#TestRunRequest.continuous">continuous test runs</a>.</p>
<p>If an item is passed to this method, test results for the item and all of
its children will be marked as outdated. If no item is passed, then all
test owned by the TestController will be marked as outdated.</p>
<p>Any test runs started before the moment this method is called, including
runs which may still be ongoing, will be marked as outdated and deprioritized
in the editor&#39;s UI.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">items</span><span>?</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a> &#124; readonly <a class="type-ref" href="#TestItem">TestItem</a>[]</td><td><div class="comment"><p>Item to mark as outdated. If undefined, all the controller&#39;s items are marked outdated.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
