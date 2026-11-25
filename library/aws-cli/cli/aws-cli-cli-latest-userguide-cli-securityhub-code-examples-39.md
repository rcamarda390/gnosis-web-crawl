---
title: "Security Hub CSPM examples using AWS CLI: update-standards-control"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Hub CSPM examples using AWS CLI: update-standards-control."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-38.md
---

# Security Hub CSPM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Hub CSPM examples using AWS CLI: update-standards-control.

## update-standards-control

<a name="securityhub_UpdateStandardsControl_cli_topic"></a>

The following code example shows how to use update-standards-control.

AWS CLI
Example 1: To disable a control
The following update-standards-control example disables the PCI.AutoScaling.1 control.

```
aws securityhub update-standards-control \
    --standards-control-arn {{"arn:aws:securityhub:us-west-2:123456789012:control/pci-dss/v/3.2.1/PCI.AutoScaling.1"}} \
    --control-status {{"DISABLED"}} \
    --disabled-reason {{"Not applicable for my service"}}
```
This command produces no output.
Example 2: To enable a control
The following update-standards-control example enables the PCI.AutoScaling.1 control.

```
aws securityhub update-standards-control \
    --standards-control-arn {{"arn:aws:securityhub:us-west-2:123456789012:control/pci-dss/v/3.2.1/PCI.AutoScaling.1"}} \
    --control-status {{"ENABLED"}}
```
This command produces no output.
For more information, see [Disabling and enabling individual controls](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-standards-enable-disable-controls.html) in the *AWS Security Hub User Guide*.
+  For API details, see [UpdateStandardsControl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/update-standards-control.html) in *AWS CLI Command Reference*.
