---
title: "VS Code API: <a name=\"Uri\"></a><span class=\"code-item\" id=391>Uri</span> (cont. 15)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Uri\"></a><span class=\"code-item\" id=391>Uri</span> (cont. 15)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-691.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-693.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Uri"></a><span class="code-item" id=391>Uri</span> (cont. 15).

## <a name="Uri"></a><span class="code-item" id=391>Uri</span> (cont. 15)

<span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">let</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080"> other</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">file</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">with</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">({ </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">scheme:</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515"> 'after'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> });</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">assert</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">ok</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">other</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">toString</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">() === </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'after:some/file/path'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">);</span></span>
<span class="line"></span></code></pre>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>

## <a name="Uri"></a><span class="code-item" id=391>Uri</span> (cont. 16)

<tr><td><span class="ident">change</span><span>: </span>{authority: <span class="type-intrinsic">string</span>, fragment: <span class="type-intrinsic">string</span>, path: <span class="type-intrinsic">string</span>, query: <span class="type-intrinsic">string</span>, scheme: <span class="type-intrinsic">string</span>}</td><td><div class="comment"><p>An object that describes a change to this Uri. To unset components use <code>null</code> or
 the empty string.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>A new Uri that reflects the given change. Will return <code>this</code> Uri if the change
 is not changing anything.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="UriHandler"></a><span class="code-item" id=2641>UriHandler</span>

<div class="comment"><p>A uri handler is responsible for handling system-wide <a href="#Uri">uris</a>.</p>
<p><em>See also</em>
<a href="#window.registerUriHandler">window.registerUriHandler</a>.</p>
</div>

#### Methods

<a name="UriHandler.handleUri"></a><span class="ts" id=2643 data-target="#details-2643" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">handleUri</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2643">
<div class="comment"><p>Handle the provided system-wide <a href="#Uri">Uri</a>.</p>
<p><em>See also</em>
<a href="#window.registerUriHandler">window.registerUriHandler</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
