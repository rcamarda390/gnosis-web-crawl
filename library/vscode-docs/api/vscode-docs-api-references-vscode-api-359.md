---
title: "VS Code API: <a name=\"LanguageConfiguration\"></a><span class=\"code-item\" id=1674>LanguageConfiguration</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageConfiguration\"></a><span class=\"code-item\" id=1674>LanguageConfiguration</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-358.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-360.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageConfiguration"></a><span class="code-item" id=1674>LanguageConfiguration</span>.

## <a name="LanguageConfiguration"></a><span class="code-item" id=1674>LanguageConfiguration</span>

<div class="comment"><p>The language configuration interfaces defines the contract between extensions
and various editor features, like automatic bracket insertion, automatic indentation etc.</p>
</div>

#### Properties

<a name="LanguageConfiguration.__characterPairSupport"></a><span class="ts" id=1690 data-target="#details-1690" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">__characterPairSupport</span><span>?</span><span>: </span>{autoClosingPairs: Array&lt;{close: <span class="type-intrinsic">string</span>, notIn: <span class="type-intrinsic">string</span>[], open: <span class="type-intrinsic">string</span>}&gt;}</span>
<div class="details collapse" id="details-1690">
<div class="comment"><p><strong>Deprecated</strong> Do not use.</p>
<ul>
<li><em>deprecated</em> - * Use the autoClosingPairs property in the language configuration file instead.</li>
</ul>
</div>
<div class="signature variable-declaration-child">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td>autoClosingPairs: Array&lt;{close: <span class="type-intrinsic">string</span>, notIn: <span class="type-intrinsic">string</span>[], open: <span class="type-intrinsic">string</span>}&gt;</td><td><div class="comment"><ul>
<li><em>deprecated</em></li>
</ul>
</div></td></tr>
</table>
</div>
</div>

## <a name="LanguageConfiguration"></a><span class="code-item" id=1674>LanguageConfiguration</span> (cont. 1)

<a name="LanguageConfiguration.__electricCharacterSupport"></a><span class="ts" id=1681 data-target="#details-1681" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">__electricCharacterSupport</span><span>?</span><span>: </span>{brackets: <span class="type-intrinsic">any</span>, docComment: {close: <span class="type-intrinsic">string</span>, lineStart: <span class="type-intrinsic">string</span>, open: <span class="type-intrinsic">string</span>, scope: <span class="type-intrinsic">string</span>}}</span>
<div class="details collapse" id="details-1681">
<div class="comment"><p><strong>Deprecated</strong> Do not use.</p>
<ul>
<li><em>deprecated</em> - Will be replaced by a better API soon.</li>
</ul>
</div>
<div class="signature variable-declaration-child">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td>brackets: <span class="type-intrinsic">any</span></td><td><div class="comment"><p>This property is deprecated and will be <strong>ignored</strong> from
the editor.</p>
<ul>
<li><em>deprecated</em></li>
</ul>
</div></td></tr>
<tr><td>docComment: {close: <span class="type-intrinsic">string</span>, lineStart: <span class="type-intrinsic">string</span>, open: <span class="type-intrinsic">string</span>, scope: <span class="type-intrinsic">string</span>}</td><td><div class="comment"><p>This property is deprecated and not fully supported anymore by
the editor (scope and lineStart are ignored).
Use the autoClosingPairs property in the language configuration file instead.</p>
<ul>
<li><em>deprecated</em></li>
</ul>
</div></td></tr>
</table>
</div>
</div>
