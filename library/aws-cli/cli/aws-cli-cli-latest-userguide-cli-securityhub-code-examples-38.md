---
title: "Security Hub CSPM examples using AWS CLI: update-organization-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Hub CSPM examples using AWS CLI: update-organization-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-37.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-39.md
---

# Security Hub CSPM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Hub CSPM examples using AWS CLI: update-organization-configuration.

## update-organization-configuration

<a name="securityhub_UpdateOrganizationConfiguration_cli_topic"></a>

The following code example shows how to use update-organization-configuration.

AWS CLI
To update how Security Hub is configured for an organization
The following update-organization-configuration example specifies that Security Hub should use central configuration to configure an organization. After running this command, the delegated Security Hub administrator can create and manage configuration policies to configure the organization. The delegated administrator can also use this command to switch from central to local configuration. If local configuration is the configuration type, the delegated administrator can choose whether to automatically enable Security Hub and default security standards in new organization accounts.

```
aws securityhub update-organization-configuration \
    --no-auto-enable \
    --organization-configuration '{{{"ConfigurationType": "CENTRAL"}}}'
```
This command produces no output.
For more information, see [Managing accounts with AWS Organizations](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts-orgs.html) in the *AWS Security Hub User Guide*.
+  For API details, see [UpdateOrganizationConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/update-organization-configuration.html) in *AWS CLI Command Reference*.

## update-security-control

<a name="securityhub_UpdateSecurityControl_cli_topic"></a>

The following code example shows how to use update-security-control.

AWS CLI
To update security control properties
The following update-security-control example specifies custom values for a Security Hub security control parameter.

```
aws securityhub update-security-control \
    --security-control-id {{ACM.1}} \
    --parameters '{{{"daysToExpiration": {"ValueType": "CUSTOM", "Value": {"Integer": 15}}}}}' \
    --last-update-reason {{"Internal compliance requirement"}}
```
This command produces no output.
For more information, see [Custom control parameters](https://docs.aws.amazon.com/securityhub/latest/userguide/custom-control-parameters.html) in the *AWS Security Hub User Guide*.
+  For API details, see [UpdateSecurityControl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/update-security-control.html) in *AWS CLI Command Reference*.

## update-security-hub-configuration

<a name="securityhub_UpdateSecurityHubConfiguration_cli_topic"></a>

The following code example shows how to use update-security-hub-configuration.

AWS CLI
To update Security Hub configuration
The following update-security-hub-configuration example configures Security Hub to automatically enable new controls for enabled standards.

```
aws securityhub update-security-hub-configuration \
    --auto-enable-controls
```
This command produces no output.
For more information, see [Enabling new controls in enabled standards automatically](https://docs.aws.amazon.com/securityhub/latest/userguide/controls-auto-enable.html) in the *AWS Security Hub User Guide*.
+  For API details, see [UpdateSecurityHubConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/update-security-hub-configuration.html) in *AWS CLI Command Reference*.
