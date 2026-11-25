---
title: "VS Code API: <a name=\"LanguageStatusItem\"></a><span class=\"code-item\" id=1815>LanguageStatusItem</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageStatusItem\"></a><span class=\"code-item\" id=1815>LanguageStatusItem</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-388.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-390.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageStatusItem"></a><span class="code-item" id=1815>LanguageStatusItem</span> (cont. 2).

## <a name="LanguageStatusItem"></a><span class="code-item" id=1815>LanguageStatusItem</span> (cont. 2)

<a name="LanguageStatusItem.severity"></a><span class="ts" id=1819 data-target="#details-1819" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">severity</span><span>: </span><a class="type-ref" href="#LanguageStatusSeverity">LanguageStatusSeverity</a></span>
<div class="details collapse" id="details-1819">
<div class="comment"><p>The severity of this item.</p>
<p>Defaults to <a href="#LanguageStatusSeverity.Information">information</a>. You can use this property to
signal to users that there is a problem that needs attention, like a missing executable or an
invalid configuration.</p>
</div>
</div>

<a name="LanguageStatusItem.text"></a><span class="ts" id=1820 data-target="#details-1820" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1820">
<div class="comment"><p>The text to show for the entry. You can embed icons in the text by leveraging the syntax:</p>
<p><code>My text $(icon-name) contains icons like $(icon-name) this one.</code></p>
<p>Where the icon-name is taken from the ThemeIcon <a href="https://code.visualstudio.com/api/references/icons-in-labels#icon-listing">icon set</a>, e.g.
<code>light-bulb</code>, <code>thumbsup</code>, <code>zap</code> etc.</p>
</div>
</div>

#### Methods

## <a name="LanguageStatusItem"></a><span class="code-item" id=1815>LanguageStatusItem</span> (cont. 3)

<a name="LanguageStatusItem.dispose"></a><span class="ts" id=1826 data-target="#details-1826" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1826">
<div class="comment"><p>Dispose and free associated resources.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="LanguageStatusSeverity"></a><span class="code-item" id=1811>LanguageStatusSeverity</span>

<div class="comment"><p>Represents the severity level of a language status.</p>
</div>

#### Enumeration Members

<a name="LanguageStatusSeverity.Information"></a><span class="ts" id=1812 data-target="#details-1812" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Information</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-1812">
<div class="comment"><p>Informational severity level.</p>
</div>
</div>

<a name="LanguageStatusSeverity.Warning"></a><span class="ts" id=1813 data-target="#details-1813" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Warning</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-1813">
<div class="comment"><p>Warning severity level.</p>
</div>
</div>

<a name="LanguageStatusSeverity.Error"></a><span class="ts" id=1814 data-target="#details-1814" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Error</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-1814">
<div class="comment"><p>Error severity level.</p>
</div>
</div>
