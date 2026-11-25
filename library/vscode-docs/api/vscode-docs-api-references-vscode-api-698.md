---
title: "VS Code API: <a name=\"Webview\"></a><span class=\"code-item\" id=2433>Webview</span> (cont. 7)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Webview\"></a><span class=\"code-item\" id=2433>Webview</span> (cont. 7)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-697.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-699.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Webview"></a><span class="code-item" id=2433>Webview</span> (cont. 7).

## <a name="Webview"></a><span class="code-item" id=2433>Webview</span> (cont. 7)

dropped because the message was not deliverable.</p>
<p>  Returns <code>true</code> if the message was posted to the webview. Messages can only be posted to
live webviews (i.e. either visible webviews or hidden webviews that set <code>retainContextWhenHidden</code>).</p>
<p>  A response of <code>true</code> does not mean that the message was actually received by the webview.
  For example, no message listeners may be have been hooked up inside the webview or the webview may
  have been destroyed after the message was posted but before it was received.</p>
<p>  If you want confirm that a message as actually received, you can try having your webview posting a
  confirmation message back to your extension.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="WebviewOptions"></a><span class="code-item" id=2427>WebviewOptions</span>

<div class="comment"><p>Content settings for a webview.</p>
</div>

#### Properties

<a name="WebviewOptions.enableCommandUris"></a><span class="ts" id=2430 data-target="#details-2430" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">enableCommandUris</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span> &#124; readonly <span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-2430">
<div class="comment"><p>Controls whether command uris are enabled in webview content or not.</p>
<p>Defaults to <code>false</code> (command uris are disabled).</p>
<p>If you pass in an array, only the commands in the array are allowed.</p>
</div>
</div>

<a name="WebviewOptions.enableForms"></a><span class="ts" id=2429 data-target="#details-2429" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">enableForms</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2429">
<div class="comment"><p>Controls whether forms are enabled in the webview content or not.</p>
<p>Defaults to true if <a href="#WebviewOptions.enableScripts">scripts are enabled</a>. Otherwise defaults to false.
Explicitly setting this property to either true or false overrides the default.</p>
</div>
</div>

<a name="WebviewOptions.enableScripts"></a><span class="ts" id=2428 data-target="#details-2428" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">enableScripts</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2428">
<div class="comment"><p>Controls whether scripts are enabled in the webview content or not.</p>
<p>Defaults to false (scripts-disabled).</p>
</div>
</div>
