---
title: "Manage extensions in enterprise environments"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/extensions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage extensions in enterprise environments."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-extensions-2.md
---

# Manage extensions in enterprise environments

> Source: https://code.visualstudio.com/docs/enterprise/extensions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage extensions in enterprise environments.

As an IT admin, you can configure extension installation and enablement in Visual Studio Code, host a private marketplace, and preinstall extensions for your development teams.

## Configure allowed extensions

> [!NOTE]
> Support for allowed extensions is available starting from VS Code version 1.96.

Use the application-wide setting(extensions.allowed) setting to control which extensions VS Code permits users to install and enable. You can allow or block extensions by publisher, extension ID, version, and platform.

By default, all extensions are allowed. With an allowlist, extensions that do not match an allow rule are blocked. If you block an extension or version that is already installed, VS Code disables it.

> [!NOTE]
> For locally supplied VSIX packages, these rules use identifiers declared in the package. They do not verify the package's origin, prevent changes to local extension files, or limit an extension's [runtime permissions](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-runtime-security.md).

## Allow or block by publisher

Use the publisher ID to allow or block all extensions from a publisher. A key without a period (.) is treated as a publisher ID.

```jsonc
"extensions.allowed": {
    "microsoft": true,
    "github": true
}
```

> [!TIP]
> Use microsoft as the publisher ID to refer to all extensions published by Microsoft, even though they might have different publisher IDs.

## Allow or block by extension

Use the full extension ID (<publisher>.<extension>) to allow or block a specific extension. A key with a period is treated as an extension ID.

```jsonc
"extensions.allowed": {
    "esbenp.prettier-vscode": true,
    "ms-azuretools.vscode-containers": false
}
```

## Allow specific versions or platforms

Pin an extension to one or more approved versions. Version ranges are not supported, so you must list each version individually. To further restrict by platform, append @<platform> to the version.

```jsonc
"extensions.allowed": {
    "dbaeumer.vscode-eslint": ["3.0.0"],
    "figma.figma-vscode-extension": ["3.0.0", "4.2.3", "4.1.2"],
    "rust-lang.rust-analyzer": ["5.0.0@win32-x64", "5.0.0@darwin-x64"]
}
```

## Allow only stable versions

Use "stable" as the value to allow all stable versions of an extension or all extensions from a publisher, while blocking pre-release versions.

```jsonc
"extensions.allowed": {
    "github.vscode-pull-request-github": "stable",
    "redhat": "stable"
}
```

## Precedence and rules

* The more specific selector takes precedence. For example, "microsoft": true and "ms-vscode.cpptools": false allows all Microsoft extensions except the C++ extension.
* Duplicate key values are not supported. Including both "microsoft": true and "microsoft": false results in an invalid configuration.
* Wildcards are not supported in extension or publisher IDs, except for "*" to allow or block all extensions. For example, "*": false blocks all extensions.

## Deploy with organization policy

Organizations can centrally manage allowed extensions by using the AllowedExtensions [policy](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md). Through device management solutions, admins can deploy and enforce the policy across all managed devices. This overrides any user-configured setting(extensions.allowed) setting on individual devices.

Screenshot showing the AllowedExtensions policy in the Local Group Policy Editor.

> [!IMPORTANT]
> If there's a syntax error in the policy value, the extensions.allowed setting is not applied. Run Developer: Show Logs from the Command Palette (kb(workbench.action.showCommands)), select Window, and check for errors.

Before deploying broadly, test the policy on a representative device:

1. Run Developer: Policy Diagnostics and confirm the effective AllowedExtensions value and source. See [Verify policy enforcement](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md).
1. Confirm that an approved extension can be installed and enabled.
1. Confirm that an explicitly blocked extension cannot be installed or enabled. If it was already installed, confirm that it is disabled.
