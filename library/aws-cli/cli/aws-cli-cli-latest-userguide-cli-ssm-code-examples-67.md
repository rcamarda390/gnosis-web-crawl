---
title: "Systems Manager examples using AWS CLI: modify-document-permission"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Systems Manager examples using AWS CLI: modify-document-permission."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-66.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-68.md
---

# Systems Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Systems Manager examples using AWS CLI: modify-document-permission.

## modify-document-permission

<a name="ssm_ModifyDocumentPermission_cli_topic"></a>

The following code example shows how to use modify-document-permission.

AWS CLI
To modify document permissions
The following modify-document-permission example shares a Systems Manager document publicly.

```
aws ssm modify-document-permission \
    --name {{"Example"}} \
    --permission-type {{"Share"}} \
    --account-ids-to-add {{"All"}}
```
This command produces no output.
For more information, see [Share a Systems Manager Document](https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-how-to-share.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [ModifyDocumentPermission](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/modify-document-permission.html) in *AWS CLI Command Reference*.

## put-compliance-items

<a name="ssm_PutComplianceItems_cli_topic"></a>

The following code example shows how to use put-compliance-items.

AWS CLI
To register a compliance type and compliance details to a designated instance
The following put-compliance-items example registers the compliance type Custom:AVCheck to the specified managed instance.

```
aws ssm put-compliance-items \
    --resource-id {{"i-1234567890abcdef0"}} \
    --resource-type {{"ManagedInstance"}} \
    --compliance-type {{"Custom:AVCheck"}} \
    --execution-summary {{"ExecutionTime=2019-02-18T16:00:00Z"}} \
    --items {{"Id=Version2.0,Title=ScanHost,Severity=CRITICAL,Status=COMPLIANT"}}
```
This command produces no output.
For more information, see [Assign custom compliance metadata using the AWS CLI](https://docs.aws.amazon.com/systems-manager/latest/userguide/compliance-custom-metadata-cli.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [PutComplianceItems](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/put-compliance-items.html) in *AWS CLI Command Reference*.

## put-inventory

<a name="ssm_PutInventory_cli_topic"></a>

The following code example shows how to use put-inventory.

AWS CLI
To assign customer metadata to an instance
The following put-inventory example assigns rack location information to an instance.
Linux version.

```
aws ssm put-inventory \
    --instance-id {{"i-016648b75dd622dab"}} \
    --items '{{[{"TypeName": "Custom:RackInfo","SchemaVersion": "1.0","CaptureTime": "2019-01-22T10:01:01Z","Content":[{"RackLocation": "Bay B/Row C/Rack D/Shelf E"}]}]}}'
```
Windows version.

```
aws ssm put-inventory {{^}}
    --instance-id {{"i-016648b75dd622dab"}} {{^}}
    --items {{"TypeName=Custom:RackInfo,SchemaVersion=1.0,CaptureTime=2019-01-22T10:01:01Z,Content=[{RackLocation='Bay B/Row C/Rack D/Shelf F'}]"}}
```
This command produces no output.
For more information, see [Working with custom inventory](https://docs.aws.amazon.com/systems-manager/latest/userguide/inventory-custom.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [PutInventory](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/put-inventory.html) in *AWS CLI Command Reference*.
