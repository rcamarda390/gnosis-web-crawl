---
title: "VS Code API: <a name=\"InputBoxValidationMessage\"></a><span class=\"code-item\" id=559>InputBoxValidationMessage</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"InputBoxValidationMessage\"></a><span class=\"code-item\" id=559>InputBoxValidationMessage</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-357.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-359.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="InputBoxValidationMessage"></a><span class="code-item" id=559>InputBoxValidationMessage</span>.

## <a name="InputBoxValidationMessage"></a><span class="code-item" id=559>InputBoxValidationMessage</span>

<div class="comment"><p>Represents a validation message for an <a href="#InputBox">InputBox</a>.</p>
</div>

#### Properties

<a name="InputBoxValidationMessage.message"></a><span class="ts" id=560 data-target="#details-560" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-560">
<div class="comment"><p>The validation message to display to the user.</p>
</div>
</div>

<a name="InputBoxValidationMessage.severity"></a><span class="ts" id=561 data-target="#details-561" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">severity</span><span>: </span><a class="type-ref" href="#InputBoxValidationSeverity">InputBoxValidationSeverity</a></span>
<div class="details collapse" id="details-561">
<div class="comment"><p>The severity level of the validation message.</p>
<p><strong>Note:</strong> When using <a href="#InputBoxValidationSeverity.Error">InputBoxValidationSeverity.Error</a>, the user will not be able to accept
the input (e.g., by pressing Enter). <a href="#InputBoxValidationSeverity.Info">Info</a> and
<a href="#InputBoxValidationSeverity.Warning">Warning</a> severities will still allow the input to be accepted.</p>
</div>
</div>

## <a name="InputBoxValidationSeverity"></a><span class="code-item" id=555>InputBoxValidationSeverity</span>

<div class="comment"><p>Severity levels for input box validation messages.</p>
</div>

#### Enumeration Members

<a name="InputBoxValidationSeverity.Info"></a><span class="ts" id=556 data-target="#details-556" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Info</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-556">
<div class="comment"><p>Indicates an informational message that does not prevent input acceptance.</p>
</div>
</div>

<a name="InputBoxValidationSeverity.Warning"></a><span class="ts" id=557 data-target="#details-557" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Warning</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-557">
<div class="comment"><p>Indicates a warning message that does not prevent input acceptance.</p>
</div>
</div>

<a name="InputBoxValidationSeverity.Error"></a><span class="ts" id=558 data-target="#details-558" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Error</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-558">
<div class="comment"><p>Indicates an error message that prevents the user from accepting the input.</p>
</div>
</div>
