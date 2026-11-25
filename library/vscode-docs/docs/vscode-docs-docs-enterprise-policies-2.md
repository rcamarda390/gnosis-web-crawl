---
title: "Centrally manage VS Code settings with policies: Step 3: Configure policy values"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/policies.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Centrally manage VS Code settings with policies: Step 3: Configure policy values."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies-3.md
---

# Centrally manage VS Code settings with policies

> Source: https://code.visualstudio.com/docs/enterprise/policies.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Centrally manage VS Code settings with policies: Step 3: Configure policy values.

## Step 3: Configure policy values

For a domain deployment, edit the Group Policy Object that applies to your target devices or users. For a local test, run gpedit.msc to open the Local Group Policy Editor.

The policies are grouped by feature under:

* Computer Configuration > Administrative Templates > Visual Studio Code
* User Configuration > Administrative Templates > Visual Studio Code

> [!TIP]
> Computer-level policies take precedence over user-level policies when both are configured.

For example, to turn off Visual Studio Code's auto-update:

1. Under Visual Studio Code, open Update and then UpdateMode.
1. Select Enabled, then choose none in the policy's value dropdown.
1. Select OK to save the changes.

For a Boolean policy, select Enabled and use the checkbox in the policy's options to set its value to true or false. The policy's Enabled state means that its configured value is enforced; it is not the value itself. Use Not Configured when you don't want the Group Policy Object to enforce that policy.

Configured values are written under Software\Policies\Microsoft\VSCode in the machine or user registry hive, depending on the scope you chose.

## Step 4: Deploy and verify the policies

Apply the Group Policy Object or assign the policy configuration through your device management solution to a test group first. After the device receives the configuration, restart VS Code and follow Verify policy enforcement.

For the UpdateMode example, confirm that the report lists UpdateMode with the value none and that the application's updater is disabled. This policy does not control [package-manager or extension updates](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-updates.md).

## macOS configuration profiles

Configuration profiles manage settings on macOS devices. A profile is an XML file (.mobileconfig) with key/value pairs that correspond to available policies.

These profiles can be deployed using Mobile Device Management (MDM) solutions or installed manually on individual devices.

## Step 1: Obtain the sample configuration profile

Starting from VS Code version 1.99, each release ships with a sample .mobileconfig file. Follow these steps to locate the sample file on a macOS device with VS Code installed:

1. Open Finder and navigate to /Applications.
1. Right-click on Visual Studio Code.app (or your VS Code variant) and select Show Package Contents.
1. Navigate to Contents/Resources/app/policies.
1. Locate the file with the .mobileconfig extension.

## Step 2: Configure policy values

1. Copy the sample .mobileconfig file to a working location (for example, your Desktop or Documents folder).
1. Open the copied file in a text editor (for example, TextEdit, VS Code, or any XML editor).
1. Find the application payload dictionary inside the PayloadContent array. Replace the corresponding policy entries with the values you want to enforce. For example:

    ```xml
    <key>AllowedExtensions</key>
    <string>{"microsoft": true, "github": true}</string>
    <key>UpdateMode</key>
    <string>start</string>
    <key>EnableFeedback</key>
    <true/>
    <key>TelemetryLevel</key>
    <string>off</string>
    ```

    This is a fragment of the application payload, not a complete configuration profile. Keep the profile's metadata and enclosing XML structure. Object-valued policies such as AllowedExtensions use JSON encoded inside an XML <string> element.

1. Remove the <key> element and its associated value for each policy you don't want to enforce. Don't add duplicate entries for a policy.
1. Save the .mobileconfig file.

> [!IMPORTANT]
> Check both the profile's XML syntax and any JSON-encoded policy values before deployment. If a value isn't applied, run Developer: Policy Diagnostics and check the Window log for errors by running Developer: Show Logs and selecting Window.
