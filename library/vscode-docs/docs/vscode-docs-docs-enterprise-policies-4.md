---
title: "Centrally manage VS Code settings with policies: Step 2: Configure policy values"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/policies.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Centrally manage VS Code settings with policies: Step 2: Configure policy values."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies-5.md
---

# Centrally manage VS Code settings with policies

> Source: https://code.visualstudio.com/docs/enterprise/policies.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Centrally manage VS Code settings with policies: Step 2: Configure policy values.

## Step 2: Configure policy values

1. Copy the sample policy.json file to a working location. For a package installation under /usr/share/code, run:

    ```bash
    sudo cp /usr/share/code/resources/app/policies/policy.json /tmp/policy.json
    ```

1. Edit the file using your preferred text editor:

    ```bash
    sudo nano /tmp/policy.json
    # or
    sudo vim /tmp/policy.json
    # or
    code /tmp/policy.json
    ```

1. Edit the policy values according to your requirements:

    Example policy.json configuration:

    ```json
    {
      "AllowedExtensions": {"microsoft": true, "github": true},
      "UpdateMode": "start",
      "EnableFeedback": true,
      "TelemetryLevel": "off"
    }
    ```

    > [!IMPORTANT]
    > If there's a syntax error in the policy value, the setting will not be applied. Run Developer: Show Logs from the Command Palette (kb(workbench.action.showCommands)), select Window, and check for errors.

1. Remove the corresponding JSON property for each policy you don't want to enforce.

Use policy names such as TelemetryLevel, not editor setting IDs such as telemetry.telemetryLevel, as the top-level keys.

## Step 3: Deploy the policies

You can now deploy the configured policies at scale to all relevant devices in your organization with an MDM solution. You can manually test the policies on a local machine before deploying them at scale.

<details name="deploy-policies-linux">
<summary>Deploy policies at scale</summary>

For enterprise Linux deployments across multiple devices, use configuration management tools such as Ansible, Puppet, Chef, or Salt to deploy the policy.json file.

These tools allow administrators to deploy, update, and remove policies remotely across all managed Linux devices in the organization.

</details>

<details name="deploy-policies-linux">
<summary>Manually test policies on a local machine</summary>

#### Step 1: Copy the policy file

1. Ensure the /etc/vscode directory exists:

    ```bash
    sudo mkdir -p /etc/vscode
    ```

    > [!NOTE]
    > You need root or sudo privileges to create the directory and manage policy files in /etc/vscode.

1. Copy the edited policy file to the /etc/vscode/ system location:

    ```bash
    sudo cp /tmp/policy.json /etc/vscode/policy.json
    ```

    Set appropriate permissions:

    ```bash
    sudo chmod 644 /etc/vscode/policy.json
    sudo chown root:root /etc/vscode/policy.json
    ```

#### Step 2: Verify the policy installation

1. Launch VS Code (or restart it if already running).
1. Follow Verify policy enforcement. For the example above, confirm that TelemetryLevel is off and UpdateMode is start.
1. Open Settings (kb(workbench.action.openSettings)) and check that the corresponding settings are managed by your organization.

> [!TIP]
> You can verify the policy file is being read by checking VS Code's logs or by attempting to change a managed setting (the change will be prevented).

#### Remove policies

To remove the policies delivered through this file, delete /etc/vscode/policy.json and restart VS Code. Other policy sources and user settings can still apply.

</details>
