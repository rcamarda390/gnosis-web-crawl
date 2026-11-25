---
title: "GuardDuty examples using AWS CLI: create-filter"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_guardduty_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use GuardDuty examples using AWS CLI: create-filter."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-guardduty-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-guardduty-code-examples-3.md
---

# GuardDuty examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_guardduty_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GuardDuty examples using AWS CLI: create-filter.

## create-filter

<a name="guardduty_CreateFilter_cli_topic"></a>

The following code example shows how to use create-filter.

AWS CLI
Example 1: To create a new filter in the current region
The following create-filter example creates a filter that matches all Portscan findings for instance created from a specific image. This does not suppress those findings.

```
aws guardduty create-filter \
    --detector-id {{b6b992d6d2f48e64bc59180bfexample}} \
    --name {{myFilterExample}} \
    --finding-criteria '{{{"Criterion": {"type": {"Eq": ["Recon:EC2/Portscan"]},"resource.instanceDetails.imageId": {"Eq": ["ami-0a7a207083example"]}}}}}'
```
Output:

```
{
    "Name": "myFilterExample"
}
```
For more information, see [Filtering GuardDuty findings](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_filter-findings.html) in the *GuardDuty User Guide*.
Example 2: To create a new filter and suppress findings in the current region
The following create-filter example creates a filter that matches all Portscan findings for instance created from a specific image. This filter archives those findings so that they do not appear in your current findings.

```
aws guardduty create-filter \
    --detector-id {{b6b992d6d2f48e64bc59180bfexample}} \
    --action {{ARCHIVE}} \
    --name {{myFilterSecondExample}} \
    --finding-criteria '{{{"Criterion": {"type": {"Eq": ["Recon:EC2/Portscan"]},"resource.instanceDetails.imageId": {"Eq": ["ami-0a7a207083example"]}}}}}'
```
Output:

```
{
    "Name": "myFilterSecondExample"
}
```
For more information, see [Filtering GuardDuty findings](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_filter-findings.html) in the *GuardDuty User Guide*.
+  For API details, see [CreateFilter](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/guardduty/create-filter.html) in *AWS CLI Command Reference*.

## create-ip-set

<a name="guardduty_CreateIpSet_cli_topic"></a>

The following code example shows how to use create-ip-set.

AWS CLI
To create and activate a trusted IP set
The following create-ip-set example creates and activates a trusted IP set in the current Region.

```
aws guardduty create-ip-set \
    --detector-id {{12abc34d567e8fa901bc2d34eexample}} \
    --name {{new-ip-set-example}} \
    --format {{TXT}} \
    --location {{s3://amzn-s3-demo-bucket/customtrustlist.csv}} \
    --activate
```
Output:

```
{
    "IpSetId": "d4b94fc952d6912b8f3060768example"
}
```
For more information, see [Working with Trusted IP Lists and Threat Lists](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_upload_lists.html) in the *GuardDuty User Guide*.
+  For API details, see [CreateIpSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/guardduty/create-ip-set.html) in *AWS CLI Command Reference*.

## create-members

<a name="guardduty_CreateMembers_cli_topic"></a>

The following code example shows how to use create-members.

AWS CLI
To associate a new member with your GuardDuty master account in the current region.
The following create-members example associates member accounts to be managed by the current account as the GuardDuty master.

```
aws guardduty create-members \
    --detector-id {{b6b992d6d2f48e64bc59180bfexample}} \
    --account-details {{AccountId=123456789111,Email=first+member@example.com}} {{AccountId=123456789222,Email=another+member@example.com}}
```
Output:

```
{
    "UnprocessedAccounts": []
}
```
For more information, see [Managing multiple accounts in Amazon GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_accounts.html) in the *Amazon GuardDuty User Guide*.
+  For API details, see [CreateMembers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/guardduty/create-members.html) in *AWS CLI Command Reference*.
