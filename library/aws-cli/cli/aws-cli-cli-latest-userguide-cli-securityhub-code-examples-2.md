---
title: "Security Hub CSPM examples using AWS CLI: batch-disable-standards"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Hub CSPM examples using AWS CLI: batch-disable-standards."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-3.md
---

# Security Hub CSPM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Hub CSPM examples using AWS CLI: batch-disable-standards.

## batch-disable-standards

<a name="securityhub_BatchDisableStandards_cli_topic"></a>

The following code example shows how to use batch-disable-standards.

AWS CLI
To disable a standard
The following batch-disable-standards example disables the standard associated with the specified subscription ARN.

```
aws securityhub batch-disable-standards \
    --standards-subscription-arns {{"arn:aws:securityhub:us-west-2:123456789012:subscription/pci-dss/v/3.2.1"}}
```
Output:

```
{
    "StandardsSubscriptions": [
        {
            "StandardsArn": "arn:aws:securityhub:us-west-2::standards/pci-dss/v/3.2.1",
            "StandardsInput": { },
            "StandardsStatus": "DELETING",
            "StandardsSubscriptionArn": "arn:aws:securityhub:us-west-2:123456789012:subscription/pci-dss/v/3.2.1"
        }
    ]
}
```
For more information, see [Disabling a security standard](https://docs.aws.amazon.com/securityhub/latest/userguide/disable-standards.html) in the *AWS Security Hub User Guide*.
+  For API details, see [BatchDisableStandards](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/batch-disable-standards.html) in *AWS CLI Command Reference*.

## batch-enable-standards

<a name="securityhub_BatchEnableStandards_cli_topic"></a>

The following code example shows how to use batch-enable-standards.

AWS CLI
To enable a standard
The following batch-enable-standards example enables the PCI DSS standard for the requesting account.

```
aws securityhub batch-enable-standards \
    --standards-subscription-requests '{{{"StandardsArn":"arn:aws:securityhub:us-west-2::standards/pci-dss/v/3.2.1"}}}'
```
Output:

```
{
    "StandardsSubscriptions": [
        {
            "StandardsArn": "arn:aws:securityhub:us-west-2::standards/pci-dss/v/3.2.1",
            "StandardsInput": { },
            "StandardsStatus": "PENDING",
            "StandardsSubscriptionArn": "arn:aws:securityhub:us-west-2:123456789012:subscription/pci-dss/v/3.2.1"
        }
    ]
}
```
For more information, see [Enabling a security standard](https://docs.aws.amazon.com/securityhub/latest/userguide/enable-standards.html) in the *AWS Security Hub User Guide*.
+  For API details, see [BatchEnableStandards](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/batch-enable-standards.html) in *AWS CLI Command Reference*.

## batch-get-automation-rules

<a name="securityhub_BatchGetAutomationRules_cli_topic"></a>

The following code example shows how to use batch-get-automation-rules.

AWS CLI
To get details for automation rules
The following batch-get-automation-rules example gets details for the specified automation rule. You can get details for one or more automation rules with a single command.

```
aws securityhub batch-get-automation-rules \
    --automation-rules-arns '{{["arn:aws:securityhub:us-west-2:123456789012:automation-rule/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"]}}'
```
Output:
