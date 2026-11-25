---
title: "VS Code API: extensions (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: extensions (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-25.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-27.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: extensions (cont. 4).

## extensions (cont. 4)

<a name="extensions.getExtension"></a><span class="ts" id=4299 data-target="#details-4299" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">getExtension</span><span>&lt;</span>T<span>&gt;</span><span>(</span><span class="ident">extensionId</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#Extension&amp;lt;T&amp;gt;">Extension</a>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-4299">
<div class="comment"><p>Get an extension by its full identifier in the form of: <code>publisher.name</code>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">extensionId</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>An extension identifier.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Extension&amp;lt;T&amp;gt;">Extension</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>An extension or <code>undefined</code>.</p>
</div></td></tr>
</table>
</div>
</div>

## l10n

<div class="comment"><p>Namespace for localization-related functionality in the extension API. To use this properly,
you must have <code>l10n</code> defined in your extension manifest and have bundle.l10n.<language>.json files.
For more information on how to generate bundle.l10n.<language>.json files, check out the
<a href="https://github.com/microsoft/vscode-l10n">vscode-l10n repo</a>.</p>
<p>Note: Built-in extensions (for example, Git, TypeScript Language Features, GitHub Authentication)
are excluded from the <code>l10n</code> property requirement. In other words, they do not need to specify
a <code>l10n</code> in the extension manifest because their translated strings come from Language Packs.</p>
</div>

#### Variables

<a name="l10n.bundle"></a><span class="ts" id=4465 data-target="#details-4465" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">bundle</span><span>: </span> &#124; <span class="type-intrinsic">undefined</span></span>
<div class="details collapse" id="details-4465">
<div class="comment"><p>The bundle of localized strings that have been loaded for the extension.
It&#39;s undefined if no bundle has been loaded. The bundle is typically not loaded if
there was no bundle found or when we are running with the default language.</p>
</div>
</div>

<a name="l10n.uri"></a><span class="ts" id=4469 data-target="#details-4469" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a> &#124; <span class="type-intrinsic">undefined</span></span>
<div class="details collapse" id="details-4469">
<div class="comment"><p>The URI of the localization bundle that has been loaded for the extension.
It&#39;s undefined if no bundle has been loaded. The bundle is typically not loaded if
there was no bundle found or when we are running with the default language.</p>
</div>
</div>

#### Functions
