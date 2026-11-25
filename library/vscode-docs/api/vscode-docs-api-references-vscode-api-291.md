---
title: "VS Code API: <a name=\"Extension\"></a><span class=\"code-item\" id=2046>Extension&lt;T&gt;</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Extension\"></a><span class=\"code-item\" id=2046>Extension&lt;T&gt;</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-290.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-292.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Extension"></a><span class="code-item" id=2046>Extension&lt;T&gt;</span>.

## <a name="Extension"></a><span class="code-item" id=2046>Extension&lt;T&gt;</span>

<div class="comment"><p>Represents an extension.</p>
<p>To get an instance of an <code>Extension</code> use <a href="#extensions.getExtension">getExtension</a>.</p>
</div>

#### Properties

<a name="Extension.exports"></a><span class="ts" id=2054 data-target="#details-2054" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">exports</span><span>: </span><span class="type-ref">T</span></span>
<div class="details collapse" id="details-2054">
<div class="comment"><p>The public API exported by this extension (return value of <code>activate</code>).
It is an invalid action to access this field before this extension has been activated.</p>
</div>
</div>

<a name="Extension.extensionKind"></a><span class="ts" id=2053 data-target="#details-2053" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">extensionKind</span><span>: </span><a class="type-ref" href="#ExtensionKind">ExtensionKind</a></span>
<div class="details collapse" id="details-2053">
<div class="comment"><p>The extension kind describes if an extension runs where the UI runs
or if an extension runs where the remote extension host runs. The extension kind
is defined in the <code>package.json</code>-file of extensions but can also be refined
via the <code>remote.extensionKind</code>-setting. When no remote extension host exists,
the value is <a href="#ExtensionKind.UI">ExtensionKind.UI</a>.</p>
</div>
</div>

## <a name="Extension"></a><span class="code-item" id=2046>Extension&lt;T&gt;</span> (cont. 1)

<a name="Extension.extensionPath"></a><span class="ts" id=2050 data-target="#details-2050" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">extensionPath</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2050">
<div class="comment"><p>The absolute file path of the directory containing this extension. Shorthand
notation for <a href="#Extension.extensionUri">Extension.extensionUri.fsPath</a> (independent of the uri scheme).</p>
</div>
</div>

<a name="Extension.extensionUri"></a><span class="ts" id=2049 data-target="#details-2049" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">extensionUri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-2049">
<div class="comment"><p>The uri of the directory containing the extension.</p>
</div>
</div>

<a name="Extension.id"></a><span class="ts" id=2048 data-target="#details-2048" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2048">
<div class="comment"><p>The canonical extension identifier in the form of: <code>publisher.name</code>.</p>
</div>
</div>

<a name="Extension.isActive"></a><span class="ts" id=2051 data-target="#details-2051" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isActive</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2051">
<div class="comment"><p><code>true</code> if the extension has been activated.</p>
</div>
</div>
