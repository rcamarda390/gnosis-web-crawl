---
title: "VS Code API: <a name=\"SignatureHelpContext\"></a><span class=\"code-item\" id=1212>SignatureHelpContext</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SignatureHelpContext\"></a><span class=\"code-item\" id=1212>SignatureHelpContext</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-518.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-520.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SignatureHelpContext"></a><span class="code-item" id=1212>SignatureHelpContext</span>.

## <a name="SignatureHelpContext"></a><span class="code-item" id=1212>SignatureHelpContext</span>

<div class="comment"><p>Additional information about the context in which a
<a href="#SignatureHelpProvider.provideSignatureHelp">SignatureHelpProvider</a> was triggered.</p>
</div>

#### Properties

<a name="SignatureHelpContext.activeSignatureHelp"></a><span class="ts" id=1216 data-target="#details-1216" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">activeSignatureHelp</span><span>: </span><a class="type-ref" href="#SignatureHelp">SignatureHelp</a></span>
<div class="details collapse" id="details-1216">
<div class="comment"><p>The currently active <a href="#SignatureHelp">SignatureHelp</a>.</p>
<p>The <code>activeSignatureHelp</code> has its <a href="#SignatureHelp.activeSignature">activeSignature</a> field updated based on
the user arrowing through available signatures.</p>
</div>
</div>

<a name="SignatureHelpContext.isRetrigger"></a><span class="ts" id=1215 data-target="#details-1215" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isRetrigger</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-1215">
<div class="comment"><p><code>true</code> if signature help was already showing when it was triggered.</p>
<p>Retriggers occur when the signature help is already active and can be caused by actions such as
typing a trigger character, a cursor move, or document content changes.</p>
</div>
</div>

## <a name="SignatureHelpContext"></a><span class="code-item" id=1212>SignatureHelpContext</span> (cont. 1)

<a name="SignatureHelpContext.triggerCharacter"></a><span class="ts" id=1214 data-target="#details-1214" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">triggerCharacter</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1214">
<div class="comment"><p>Character that caused signature help to be triggered.</p>
<p>This is <code>undefined</code> when signature help is not triggered by typing, such as when manually invoking
signature help or when moving the cursor.</p>
</div>
</div>

<a name="SignatureHelpContext.triggerKind"></a><span class="ts" id=1213 data-target="#details-1213" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">triggerKind</span><span>: </span><a class="type-ref" href="#SignatureHelpTriggerKind">SignatureHelpTriggerKind</a></span>
<div class="details collapse" id="details-1213">
<div class="comment"><p>Action that caused signature help to be triggered.</p>
</div>
</div>

## <a name="SignatureHelpProvider"></a><span class="code-item" id=1217>SignatureHelpProvider</span>

<div class="comment"><p>The signature help provider interface defines the contract between extensions and
the <a href="https://code.visualstudio.com/docs/editor/intellisense">parameter hints</a>-feature.</p>
</div>

#### Methods
