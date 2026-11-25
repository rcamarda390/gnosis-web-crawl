---
title: "VS Code API: <a name=\"InlineValueVariableLookup\"></a><span class=\"code-item\" id=759>InlineValueVariableLookup</span> (co"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"InlineValueVariableLookup\"></a><span class=\"code-item\" id=759>InlineValueVariableLookup</span> (co."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-351.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-353.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="InlineValueVariableLookup"></a><span class="code-item" id=759>InlineValueVariableLookup</span> (co.

## <a name="InlineValueVariableLookup"></a><span class="code-item" id=759>InlineValueVariableLookup</span> (cont. 1)

<a name="InlineValueVariableLookup.InlineValueVariableLookup"></a><span class="ts" id=761 data-target="#details-761" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">InlineValueVariableLookup</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">variableName</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">caseSensitiveLookup</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><a class="type-ref" href="#InlineValueVariableLookup">InlineValueVariableLookup</a></span>
<div class="details collapse" id="details-761">
<div class="comment"><p>Creates a new InlineValueVariableLookup object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The document line where to show the inline value.</p>
</div></td></tr>
<tr><td><span class="ident">variableName</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The name of the variable to look up.</p>
</div></td></tr>
<tr><td><span class="ident">caseSensitiveLookup</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>How to perform the lookup. If missing lookup is case sensitive.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#InlineValueVariableLookup">InlineValueVariableLookup</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="InlineValueVariableLookup"></a><span class="code-item" id=759>InlineValueVariableLookup</span> (cont. 2)

<a name="InlineValueVariableLookup.caseSensitiveLookup"></a><span class="ts" id=767 data-target="#details-767" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">caseSensitiveLookup</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-767">
<div class="comment"><p>How to perform the lookup.</p>
</div>
</div>

<a name="InlineValueVariableLookup.range"></a><span class="ts" id=765 data-target="#details-765" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-765">
<div class="comment"><p>The document range for which the inline value applies.
The range is used to extract the variable name from the underlying document.</p>
</div>
</div>

<a name="InlineValueVariableLookup.variableName"></a><span class="ts" id=766 data-target="#details-766" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">variableName</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-766">
<div class="comment"><p>If specified the name of the variable to look up.</p>
</div>
</div>
