---
title: "Centrally manage VS Code settings with policies"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/policies.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Centrally manage VS Code settings with policies."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies-2.md
---

# Centrally manage VS Code settings with policies

> Source: https://code.visualstudio.com/docs/enterprise/policies.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Centrally manage VS Code settings with policies.

Enterprise policies in Visual Studio Code enable organizations to centrally manage VS Code settings for their development teams to ensure consistency and compatibility across their organization. When a policy value is set, the value overrides the VS Code setting value configured at any level (default, user, and workspace).

IT admins can deploy and enforce specific VS Code configurations on users' devices through different device management solutions. VS Code supports applying policies on Windows, macOS, and Linux.

Go directly to your task:

* Deploy policies on Windows.
* Deploy policies on macOS.
* Deploy policies on Linux.
* Verify applied policies.
* Look up a policy.

Screenshot showing that the 'Extensions: Allowed' setting is managed by the organization.

In this article, you learn which enterprise policies are available in VS Code and how to configure them on different operating systems.

Choose policy values by following the guidance for [extensions](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-extensions.md), [AI features](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), [telemetry](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-telemetry.md), and [updates](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-updates.md). For AI controls, also review [precedence and management scope](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

> [!IMPORTANT]
> Sample policy files are configuration examples, not a recommended organizational baseline. Before deployment, remove policies you don't intend to enforce and verify the remaining values on a test device.

## Windows group policies

VS Code has support for [Windows Registry-based Group Policy](https://learn.microsoft.com/previous-versions/windows/desktop/policy/implementing-registry-based-policy).

You can deploy policies through Active Directory Group Policy or a device management solution such as Microsoft Intune. Use the Local Group Policy Editor to test policies on an individual device.

## Step 1: Obtain the sample ADMX and ADML files

Starting from VS Code version 1.69, each release ships with a policies directory containing ADMX template files that define the available policies.

You can get the ADMX and ADML files from either an existing installation or by downloading and extracting the VS Code zip archive. Follow these steps to obtain the files:

1. Download the [VS Code zip archive](https://code.visualstudio.com/download) for your version of VS Code.
1. Extract the zip file to a temporary location.
1. Navigate to the policies folder in the extracted files. This folder contains the ADMX template file (for example, VSCode.admx) and a folder for each language, such as en-us, with the ADML file for that language.

## Step 2: Install or import the policy templates

Make the templates available to your management tool before configuring values:

* For Active Directory environments, copy the ADMX and language-specific ADML files to the [Central Store](https://learn.microsoft.com/troubleshoot/windows-client/group-policy/create-and-manage-central-store).
* For cloud-managed devices, import the ADMX and ADML files into your management solution, then configure and assign the imported administrative template policies.
* For a local test, install the files as described below.

<details>
<summary>Install templates for a local test</summary>

1. Copy the VSCode.admx file to C:\Windows\PolicyDefinitions.
1. Copy the ADML file from the folder for your language (for example, en-us\VSCode.adml) to C:\Windows\PolicyDefinitions\<your-locale> (for example, C:\Windows\PolicyDefinitions\en-US).

> [!NOTE]
> You need administrator privileges to copy files to the PolicyDefinitions directory and a Windows edition that includes the Local Group Policy Editor.

</details>
