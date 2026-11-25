---
title: "Systems Manager examples using AWS CLI: create-ops-item"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Systems Manager examples using AWS CLI: create-ops-item."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-7.md
---

# Systems Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Systems Manager examples using AWS CLI: create-ops-item.

## create-ops-item

<a name="ssm_CreateOpsItem_cli_topic"></a>

The following code example shows how to use create-ops-item.

AWS CLI
To create an OpsItems
The following create-ops-item example uses the /aws/resources key in OperationalData to create an OpsItem with an Amazon DynamoDB related resource.

```
aws ssm create-ops-item \
    --title {{"EC2 instance disk full"}} \
    --description {{"Log clean up may have failed which caused the disk to be full"}} \
    --priority {{2}} \
    --source {{ec2}} \
    --operational-data '{{{"/aws/resources":{"Value":"[{\"arn\": \"arn:aws:dynamodb:us-west-2:12345678:table/OpsItems\"}]","Type":"SearchableString"}}}}' \
    --notifications Arn="arn:aws:sns:us-west-2:12345678:TestUser"
```
Output:

```
{
    "OpsItemId": "oi-1a2b3c4d5e6f"
}
```
For more information, see [Creating OpsItems manually (AWS CLI)](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter-creating-OpsItems-CLI.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [CreateOpsItem](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/create-ops-item.html) in *AWS CLI Command Reference*.

## create-patch-baseline

<a name="ssm_CreatePatchBaseline_cli_topic"></a>

The following code example shows how to use create-patch-baseline.

AWS CLI
Example 1: To create a patch baseline with auto-approval
The following create-patch-baseline example creates a patch baseline for Windows Server that approves patches for a production environment seven days after they are released by Microsoft.

```
aws ssm create-patch-baseline \
    --name {{"Windows-Production-Baseline-AutoApproval"}} \
    --operating-system {{"WINDOWS"}} \
    --approval-rules {{"PatchRules=[{PatchFilterGroup={PatchFilters=[{Key=MSRC_SEVERITY,Values=[Critical,Important,Moderate]},{Key=CLASSIFICATION,Values=[SecurityUpdates,Updates,UpdateRollups,CriticalUpdates]}]},ApproveAfterDays=7}]"}} \
    --description {{"Baseline containing all updates approved for Windows Server production systems"}}
```
Output:

```
{
    "BaselineId": "pb-045f10b4f3EXAMPLE"
}
```
Example 2: To create a patch baseline with an approval cutoff date
The following create-patch-baseline example creates a patch baseline for Windows Server that approves all patches for a production environment that are released on or before July 7, 2020.

```
aws ssm create-patch-baseline \
    --name {{"Windows-Production-Baseline-AutoApproval"}} \
    --operating-system {{"WINDOWS"}} \
    --approval-rules {{"PatchRules=[{PatchFilterGroup={PatchFilters=[{Key=MSRC_SEVERITY,Values=[Critical,Important,Moderate]},{Key=CLASSIFICATION,Values=[SecurityUpdates,Updates,UpdateRollups,CriticalUpdates]}]},ApproveUntilDate=2020-07-07}]"}} \
    --description {{"Baseline containing all updates approved for Windows Server production systems"}}
```
Output:

## create-patch-baseline (cont. 1)

```
{
    "BaselineId": "pb-045f10b4f3EXAMPLE"
}
```
Example 3: To create a patch baseline with approval rules stored in a JSON file
The following create-patch-baseline example creates a patch baseline for Amazon Linux 2017.09 that approves patches for a production environment seven days after they are released, specifies approval rules for the patch baseline, and specifies a custom repository for patches.

```
aws ssm create-patch-baseline \
    --cli-input-json {{file://my-amazon-linux-approval-rules-and-repo.json}}
```
Contents of my-amazon-linux-approval-rules-and-repo.json:
