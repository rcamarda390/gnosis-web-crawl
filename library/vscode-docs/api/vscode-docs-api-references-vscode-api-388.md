---
title: "VS Code API: <a name=\"LanguageStatusItem\"></a><span class=\"code-item\" id=1815>LanguageStatusItem</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageStatusItem\"></a><span class=\"code-item\" id=1815>LanguageStatusItem</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-387.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-389.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageStatusItem"></a><span class="code-item" id=1815>LanguageStatusItem</span>.

## <a name="LanguageStatusItem"></a><span class="code-item" id=1815>LanguageStatusItem</span>

<div class="comment"><p>A language status item is the preferred way to present language status reports for the active text editors,
such as selected linter or notifying about a configuration problem.</p>
</div>

#### Properties

<a name="LanguageStatusItem.accessibilityInformation"></a><span class="ts" id=1824 data-target="#details-1824" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">accessibilityInformation</span><span>?</span><span>: </span><a class="type-ref" href="#AccessibilityInformation">AccessibilityInformation</a></span>
<div class="details collapse" id="details-1824">
<div class="comment"><p>Accessibility information used when a screen reader interacts with this item</p>
</div>
</div>

<a name="LanguageStatusItem.busy"></a><span class="ts" id=1822 data-target="#details-1822" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">busy</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-1822">
<div class="comment"><p>Controls whether the item is shown as &quot;busy&quot;. Defaults to <code>false</code>.</p>
</div>
</div>

<a name="LanguageStatusItem.command"></a><span class="ts" id=1823 data-target="#details-1823" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">command</span><span>: </span><a class="type-ref" href="#Command">Command</a></span>
<div class="details collapse" id="details-1823">
<div class="comment"><p>A <a href="#Command">command</a> for this item.</p>
</div>
</div>

## <a name="LanguageStatusItem"></a><span class="code-item" id=1815>LanguageStatusItem</span> (cont. 1)

<a name="LanguageStatusItem.detail"></a><span class="ts" id=1821 data-target="#details-1821" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">detail</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1821">
<div class="comment"><p>Optional, human-readable details for this item.</p>
</div>
</div>

<a name="LanguageStatusItem.id"></a><span class="ts" id=1816 data-target="#details-1816" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1816">
<div class="comment"><p>The identifier of this item.</p>
</div>
</div>

<a name="LanguageStatusItem.name"></a><span class="ts" id=1817 data-target="#details-1817" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1817">
<div class="comment"><p>The short name of this item, like &#39;Java Language Status&#39;, etc.</p>
</div>
</div>

<a name="LanguageStatusItem.selector"></a><span class="ts" id=1818 data-target="#details-1818" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a></span>
<div class="details collapse" id="details-1818">
<div class="comment"><p>A <a href="#DocumentSelector">selector</a> that defines for what editors
this item shows.</p>
</div>
</div>
