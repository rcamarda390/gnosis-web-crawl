---
title: "Security Hub CSPM examples using AWS CLI: start-configuration-policy-disassociation"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Hub CSPM examples using AWS CLI: start-configuration-policy-disassociation."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-34.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-36.md
---

# Security Hub CSPM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Hub CSPM examples using AWS CLI: start-configuration-policy-disassociation.

## start-configuration-policy-disassociation

<a name="securityhub_StartConfigurationPolicyDisassociation_cli_topic"></a>

The following code example shows how to use start-configuration-policy-disassociation.

AWS CLI
Example 1: To disassociate a configuration policy
The following start-configuration-policy-disassociation example disassociates a configuration policy from the specified organizational unit. A configuration may be disassociated from a target account, organizational unit, or the root.

```
aws securityhub start-configuration-policy-disassociation \
    --configuration-policy-identifier {{"arn:aws:securityhub:us-west-2:123456789012:configuration-policy/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"}} \
    --target '{{{"OrganizationalUnitId": "ou-6hi7-8j91kl2m"}}}'
```
This command produces no output.
For more information, see [Disassociating a configuration from accounts and OUs](https://docs.aws.amazon.com/securityhub/latest/userguide/disassociate-policy.html) in the *AWS Security Hub User Guide*.
Example 2: To disassociate a self-managed configuration
The following start-configuration-policy-disassociation example disassociates a self-managed configuration from the specified account.

```
aws securityhub start-configuration-policy-disassociation \
    --configuration-policy-identifier {{"SELF_MANAGED_SECURITY_HUB"}} \
    --target '{{{"AccountId": "123456789012"}}}'
```
This command produces no output.
For more information, see [Disassociating a configuration from accounts and OUs](https://docs.aws.amazon.com/securityhub/latest/userguide/disassociate-policy.html) in the *AWS Security Hub User Guide*.
+  For API details, see [StartConfigurationPolicyDisassociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/start-configuration-policy-disassociation.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="securityhub_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To assign a tag to a resource
The following tag-resource example assigns values for the Department and Area tags to the specified hub resource.

```
aws securityhub tag-resource \
    --resource-arn {{"arn:aws:securityhub:us-west-2:123456789012:hub/default"}} \
    --tags '{{{"Department":"Operations", "Area":"USMidwest"}}}'
```
This command produces no output.
For more information, see [AWS::SecurityHub::Hub](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-securityhub-hub.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="securityhub_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag value from a resource
The following untag-resource example removes the Department tag from the specified hub resource.

```
aws securityhub untag-resource \
    --resource-arn {{"arn:aws:securityhub:us-west-2:123456789012:hub/default"}} \
    --tag-keys {{"Department"}}
```
This command produces no output.
For more information, see [AWS::SecurityHub::Hub](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-securityhub-hub.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/untag-resource.html) in *AWS CLI Command Reference*.
