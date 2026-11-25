---
title: "VS Code API: l10n (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: l10n (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-28.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-30.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: l10n (cont. 5).

## l10n (cont. 5)

<a name="l10n.t"></a><span class="ts" id=4459 data-target="#details-4459" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">t</span><span>(</span><span class="ident">options</span><span>: </span>{args: Array&lt;<span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">number</span> &#124; <span class="type-intrinsic">boolean</span>&gt; &#124; <span class="type-ref-ts">Record</span>&lt;<span class="type-intrinsic">string</span>, <span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">number</span> &#124; <span class="type-intrinsic">boolean</span>&gt;, comment: <span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">string</span>[], message: <span class="type-intrinsic">string</span>}<span>)</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4459">
<div class="comment"><p>Marks a string for localization. If a localized bundle is available for the language specified by
<a href="#env.language">env.language</a> and the bundle has a localized value for this message, then that localized
value will be returned (with injected args values for any templated values).</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>

## l10n (cont. 6)

<tr><td><span class="ident">options</span><span>: </span>{args: Array&lt;<span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">number</span> &#124; <span class="type-intrinsic">boolean</span>&gt; &#124; <span class="type-ref-ts">Record</span>&lt;<span class="type-intrinsic">string</span>, <span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">number</span> &#124; <span class="type-intrinsic">boolean</span>&gt;, comment: <span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">string</span>[], message: <span class="type-intrinsic">string</span>}</td><td><div class="comment"><p>The options to use when localizing the message.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">string</span></td><td><div class="comment"><p>localized string with injected arguments.</p>
</div></td></tr>
</table>
</div>
</div>

## languages

<div class="comment"><p>Namespace for participating in language-specific editor <a href="https://code.visualstudio.com/docs/editor/editingevolved">features</a>,
like IntelliSense, code actions, diagnostics etc.</p>
<p>Many programming languages exist and there is huge variety in syntaxes, semantics, and paradigms. Despite that, features
like automatic word-completion, code navigation, or code checking have become popular across different tools for different
programming languages.</p>
<p>The editor provides an API that makes it simple to provide such common features by having all UI and actions already in place and
by allowing you to participate by providing data only. For instance, to contribute a hover all you have to do is provide a function
that can be called with a <a href="#TextDocument">TextDocument</a> and a <a href="#Position">Position</a> returning hover info. The rest, like tracking the
mouse, positioning the hover, keeping the hover stable etc. is taken care of by the editor.</p>
<pre class="shiki" data-lang="javascript" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">languages</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">registerHoverProvider</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'javascript'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, {</span></span>
