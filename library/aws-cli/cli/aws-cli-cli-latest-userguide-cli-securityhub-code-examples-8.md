---
title: "Security Hub CSPM examples using AWS CLI: batch-update-standards-control-associations"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Hub CSPM examples using AWS CLI: batch-update-standards-control-associations."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-9.md
---

# Security Hub CSPM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Hub CSPM examples using AWS CLI: batch-update-standards-control-associations.

## batch-update-standards-control-associations

<a name="securityhub_BatchUpdateStandardsControlAssociations_cli_topic"></a>

The following code example shows how to use batch-update-standards-control-associations.

AWS CLI
To update the enablement status of a control in enabled standards
The following batch-update-standards-control-associations example disables CloudTrail.1 in the specified standards.

```
aws securityhub batch-update-standards-control-associations \
    --standards-control-association-updates '{{[{"SecurityControlId": "CloudTrail.1", "StandardsArn": "arn:aws:securityhub:::ruleset/cis-aws-foundations-benchmark/v/1.2.0", "AssociationStatus": "DISABLED", "UpdatedReason": "Not applicable to environment"}, {"SecurityControlId": "CloudTrail.1", "StandardsArn": "arn:aws:securityhub:::standards/cis-aws-foundations-benchmark/v/1.4.0", "AssociationStatus": "DISABLED", "UpdatedReason": "Not applicable to environment"}]}}'
```
Output:

```
{
    "UnprocessedAssociationUpdates": []
}
```
For more information, see [Enabling and disabling controls in specific standards](https://docs.aws.amazon.com/securityhub/latest/userguide/controls-configure.html) and [Enabling and disabling controls in all standards](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-standards-enable-disable-controls.html) in the *AWS Security Hub User Guide*.
+  For API details, see [BatchUpdateStandardsControlAssociations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/batch-update-standards-control-associations.html) in *AWS CLI Command Reference*.

## create-action-target

<a name="securityhub_CreateActionTarget_cli_topic"></a>

The following code example shows how to use create-action-target.

AWS CLI
To create a custom action
The following create-action-target example creates a custom action. It provides the name, description, and identifier for the action.

```
aws securityhub create-action-target \
    --name {{"Send to remediation"}} \
    --description {{"Action to send the finding for remediation tracking"}} \
    --id {{"Remediation"}}
```
Output:

```
{
    "ActionTargetArn": "arn:aws:securityhub:us-west-2:123456789012:action/custom/Remediation"
}
```
For more information, see [Creating a custom action and associating it with a CloudWatch Events rule](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-cwe-configure.html) in the *AWS Security Hub User Guide*.
+  For API details, see [CreateActionTarget](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/create-action-target.html) in *AWS CLI Command Reference*.
