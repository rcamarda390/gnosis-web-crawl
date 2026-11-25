---
title: "Centrally manage VS Code settings with policies: Step 3: Deploy the policies"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/policies.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Centrally manage VS Code settings with policies: Step 3: Deploy the policies."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies-4.md
---

# Centrally manage VS Code settings with policies

> Source: https://code.visualstudio.com/docs/enterprise/policies.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Centrally manage VS Code settings with policies: Step 3: Deploy the policies.

## Step 3: Deploy the policies

You can now deploy the configured policies at scale to all relevant devices in your organization with an MDM solution. You can manually test the policies on a local machine before deploying them at scale.

<details name="deploy-policies-mac">
<summary>Deploy profiles at scale</summary>

For enterprise deployments across multiple devices, use Mobile Device Management (MDM) solutions such as:

* [Microsoft Intune](https://learn.microsoft.com/mem/intune/configuration/device-profiles)
* Apple Business Manager with MDM

For installation and removal steps for your macOS version, refer to [Apple's configuration profile documentation](https://support.apple.com/guide/mac-help/configuration-profiles-standardize-settings-mh35561/mac).

</details>

<details name="deploy-policies-mac">
<summary>Manually test policies on a local machine</summary>

## Configure policies manually

Follow these steps to manually test your VS Code policy configuration on a macOS device before deploying at scale:

#### Step 1: Install the configuration profile

1. Save your edited .mobileconfig file.
1. Double-click the .mobileconfig file in Finder.
1. Open System Settings > General > Device Management. On older macOS versions, find Profiles in System Settings or System Preferences.
1. Open the downloaded profile, review its details, and follow the prompts to install it.
1. If prompted, authenticate with your administrator credentials.
1. Confirm the installation when prompted.

#### Step 2: Verify the profile installation

1. Open System Settings > General > Device Management, or Profiles on older macOS versions.
1. Verify that your VS Code configuration profile appears in the list.
1. Restart VS Code and follow Verify policy enforcement. For the example above, confirm that TelemetryLevel is off and UpdateMode is start.

> [!NOTE]
> Policies take effect immediately for new VS Code instances. You may need to restart VS Code if it's already running.

#### Remove a configuration profile

To remove a manually installed test profile:

1. Open System Settings > General > Device Management, or Profiles on older macOS versions.
1. Select the VS Code configuration profile.
1. Select the Remove (or -) button.
1. Authenticate with your administrator credentials to confirm removal.

For profiles deployed through device management, remove the assignment through that management solution. Removing a profile stops it from enforcing its values; other policies and user settings can still apply.

</details>

## Linux JSON policies

Starting from VS Code version 1.106, you can configure VS Code setting policies on Linux devices by placing a JSON policy file at /etc/vscode/policy.json. This approach uses a simple JSON format to define policy values.

Deploy the file through your configuration management solution or install it manually on a test device.

## Step 1: Obtain the sample policy file

Starting from VS Code version 1.106, each release ships with a sample policy.json file. You can obtain it from either an existing installation or by downloading and extracting the VS Code archive. The file is located in the resources/app/policies directory.
