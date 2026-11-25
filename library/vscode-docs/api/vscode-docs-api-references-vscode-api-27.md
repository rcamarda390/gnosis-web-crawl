---
title: "VS Code API: l10n (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: l10n (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-26.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-28.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: l10n (cont. 1).

## l10n (cont. 1)

<a name="l10n.t"></a><span class="ts" id=4453 data-target="#details-4453" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">t</span><span>(</span><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span>, <span>...</span><span class="ident">args</span><span>: </span>Array&lt;<span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">number</span> &#124; <span class="type-intrinsic">boolean</span>&gt;<span>)</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4453">
<div class="comment"><p>Marks a string for localization. If a localized bundle is available for the language specified by
<a href="#env.language">env.language</a> and the bundle has a localized value for this message, then that localized
value will be returned (with injected <a href="#l10n.t.args">args</a> values for any templated values).</p>
<p><strong>Example</strong></p>
<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">l10n</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">t</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'Hello {0}!'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'World'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">);</span></span>
<span class="line"></span></code></pre>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>

## l10n (cont. 2)

<tr><td><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The message to localize. Supports index templating where strings like <code>{0}</code> and <code>{1}</code> are
replaced by the item at that index in the <a href="#l10n.t.args">args</a> array.</p>
</div></td></tr>
<tr><td><span>...</span><span class="ident">args</span><span>: </span>Array&lt;<span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">number</span> &#124; <span class="type-intrinsic">boolean</span>&gt;</td><td><div class="comment"><p>The arguments to be used in the localized string. The index of the argument is used to
match the template placeholder in the localized string.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">string</span></td><td><div class="comment"><p>localized string with injected arguments.</p>
</div></td></tr>
</table>
</div>
</div>
