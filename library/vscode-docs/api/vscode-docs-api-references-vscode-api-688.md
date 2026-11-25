---
title: "VS Code API: <a name=\"Uri\"></a><span class=\"code-item\" id=391>Uri</span> (cont. 7)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Uri\"></a><span class=\"code-item\" id=391>Uri</span> (cont. 7)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-687.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-689.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Uri"></a><span class="code-item" id=391>Uri</span> (cont. 7).

## <a name="Uri"></a><span class="code-item" id=391>Uri</span> (cont. 7)

<a name="Uri.parse"></a><span class="ts" id=393 data-target="#details-393" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">parse</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">strict</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-393">
<div class="comment"><p>Create an URI from a string, e.g. <code>http://www.example.com/some/path</code>,
<code>file:///usr/home</code>, or <code>scheme:with/path</code>.</p>
<p><em>Note</em> that for a while uris without a <code>scheme</code> were accepted. That is not correct
as all uris should have a scheme. To avoid breakage of existing code the optional
<code>strict</code>-argument has been added. We <em>strongly</em> advise to use it, e.g. <code>Uri.parse(&#39;my:uri&#39;, true)</code></p>
<p><em>See also</em>
<a href="#Uri.toString">Uri.toString</a></p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The string value of an Uri.</p>
</div></td></tr>
<tr><td><span class="ident">strict</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>Throw an error when <code>value</code> is empty or when no <code>scheme</code> can be parsed.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>A new Uri instance.</p>
</div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="Uri"></a><span class="code-item" id=391>Uri</span> (cont. 8)

<a name="Uri.authority"></a><span class="ts" id=420 data-target="#details-420" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">authority</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-420">
<div class="comment"><p>Authority is the <code>www.example.com</code> part of <code>http://www.example.com/some/path?query#fragment</code>.
The part between the first double slashes and the next slash.</p>
</div>
</div>

<a name="Uri.fragment"></a><span class="ts" id=423 data-target="#details-423" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">fragment</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-423">
<div class="comment"><p>Fragment is the <code>fragment</code> part of <code>http://www.example.com/some/path?query#fragment</code>.</p>
</div>
</div>
