---
title: "VS Code API: <a name=\"Uri\"></a><span class=\"code-item\" id=391>Uri</span> (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Uri\"></a><span class=\"code-item\" id=391>Uri</span> (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-686.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-688.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Uri"></a><span class="code-item" id=391>Uri</span> (cont. 4).

## <a name="Uri"></a><span class="code-item" id=391>Uri</span> (cont. 4)

<a name="Uri.from"></a><span class="ts" id=404 data-target="#details-404" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">from</span><span>(</span><span class="ident">components</span><span>: </span>{authority: <span class="type-intrinsic">string</span>, fragment: <span class="type-intrinsic">string</span>, path: <span class="type-intrinsic">string</span>, query: <span class="type-intrinsic">string</span>, scheme: <span class="type-intrinsic">string</span>}<span>)</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-404">
<div class="comment"><p>Create an URI from its component parts</p>
<p><em>See also</em>
<a href="#Uri.toString">Uri.toString</a></p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">components</span><span>: </span>{authority: <span class="type-intrinsic">string</span>, fragment: <span class="type-intrinsic">string</span>, path: <span class="type-intrinsic">string</span>, query: <span class="type-intrinsic">string</span>, scheme: <span class="type-intrinsic">string</span>}</td><td><div class="comment"><p>The component parts of an Uri.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>A new Uri instance.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="Uri"></a><span class="code-item" id=391>Uri</span> (cont. 5)

<a name="Uri.joinPath"></a><span class="ts" id=400 data-target="#details-400" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">joinPath</span><span>(</span><span class="ident">base</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span>...</span><span class="ident">pathSegments</span><span>: </span><span class="type-intrinsic">string</span>[]<span>)</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-400">
<div class="comment"><p>Create a new uri which path is the result of joining
the path of the base uri with the provided path segments.</p>
<ul>
<li>Note 1: <code>joinPath</code> only affects the path component
and all other components (scheme, authority, query, and fragment) are
left as they are.</li>
<li>Note 2: The base uri must have a path; an error is thrown otherwise.</li>
</ul>
<p>The path segments are normalized in the following ways:</p>
<ul>
<li>sequences of path separators (<code>/</code> or <code>\</code>) are replaced with a single separator</li>
<li>for <code>file</code>-uris on windows, the backslash-character (``) is considered a path-separator</li>
<li>the <code>..</code>-segment denotes the parent segment, the <code>.</code> denotes the current segment</li>
<li>paths have a root which always remains, for instance on windows drive-letters are roots
so that is true: <code>joinPath(Uri.file(&#39;file:///c:/root&#39;), &#39;../../other&#39;).fsPath === &#39;c:/other&#39;</code></li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">base</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>An uri. Must have a path.</p>
</div></td></tr>

## <a name="Uri"></a><span class="code-item" id=391>Uri</span> (cont. 6)

<tr><td><span>...</span><span class="ident">pathSegments</span><span>: </span><span class="type-intrinsic">string</span>[]</td><td><div class="comment"><p>One more more path fragments</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>A new uri which path is joined with the given fragments</p>
</div></td></tr>
</table>
</div>
</div>
