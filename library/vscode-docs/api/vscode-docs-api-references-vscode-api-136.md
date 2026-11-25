---
title: "VS Code API: <a name=\"AutoClosingPair\"></a><span class=\"code-item\" id=1670>AutoClosingPair</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"AutoClosingPair\"></a><span class=\"code-item\" id=1670>AutoClosingPair</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-135.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-137.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="AutoClosingPair"></a><span class="code-item" id=1670>AutoClosingPair</span>.

## <a name="AutoClosingPair"></a><span class="code-item" id=1670>AutoClosingPair</span>

<div class="comment"><p>Describes pairs of strings where the close string will be automatically inserted when typing the opening string.</p>
</div>

#### Properties

<a name="AutoClosingPair.close"></a><span class="ts" id=1672 data-target="#details-1672" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">close</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1672">
<div class="comment"><p>The closing string that will be automatically inserted when typing the opening string.</p>
</div>
</div>

<a name="AutoClosingPair.notIn"></a><span class="ts" id=1673 data-target="#details-1673" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">notIn</span><span>?</span><span>: </span><a class="type-ref" href="#SyntaxTokenType">SyntaxTokenType</a>[]</span>
<div class="details collapse" id="details-1673">
<div class="comment"><p>A set of tokens where the pair should not be auto closed.</p>
</div>
</div>

<a name="AutoClosingPair.open"></a><span class="ts" id=1671 data-target="#details-1671" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">open</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1671">
<div class="comment"><p>The string that will trigger the automatic insertion of the closing string.</p>
</div>
</div>

## <a name="BranchCoverage"></a><span class="code-item" id=4696>BranchCoverage</span>

<div class="comment"><p>Contains coverage information for a branch of a <a href="#StatementCoverage">StatementCoverage</a>.</p>
</div>

#### Constructors

## <a name="BranchCoverage"></a><span class="code-item" id=4696>BranchCoverage</span> (cont. 1)

<a name="BranchCoverage.BranchCoverage"></a><span class="ts" id=4698 data-target="#details-4698" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">BranchCoverage</span><span>(</span><span class="ident">executed</span><span>: </span><span class="type-intrinsic">number</span> &#124; <span class="type-intrinsic">boolean</span>, <span class="ident">location</span><span>?</span><span>: </span><a class="type-ref" href="#Range">Range</a> &#124; <a class="type-ref" href="#Position">Position</a>, <span class="ident">label</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#BranchCoverage">BranchCoverage</a></span>
<div class="details collapse" id="details-4698">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">executed</span><span>: </span><span class="type-intrinsic">number</span> &#124; <span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>The number of times this branch was executed, or a
boolean indicating  whether it was executed if the exact count is
unknown. If zero or false, the branch will be marked as un-covered.</p>
</div></td></tr>
<tr><td><span class="ident">location</span><span>?</span><span>: </span><a class="type-ref" href="#Range">Range</a> &#124; <a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The branch position.</p>
</div></td></tr>
<tr><td><span class="ident">label</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#BranchCoverage">BranchCoverage</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
