---
title: "Security Lake examples using AWS CLI: delete-custom-log-source"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securitylake_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Lake examples using AWS CLI: delete-custom-log-source."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securitylake-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securitylake-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securitylake-code-examples-7.md
---

# Security Lake examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securitylake_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Lake examples using AWS CLI: delete-custom-log-source.

## delete-custom-log-source

<a name="securitylake_DeleteCustomLogSource_cli_topic"></a>

The following code example shows how to use delete-custom-log-source.

AWS CLI
To remove a custom source.
The following delete-custom-log-source example deletes a custom source in the designated log provider account in the designated Region.

```
aws securitylake delete-custom-log-source \
    --source-name {{"CustomSourceName"}}
```
This command produces no output.
For more information, see [Deleting a custom source](https://docs.aws.amazon.com/security-lake/latest/userguide/delete-custom-source.html) in the *Amazon Security Lake User Guide*.
+  For API details, see [DeleteCustomLogSource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securitylake/delete-custom-log-source.html) in *AWS CLI Command Reference*.

## delete-data-lake-organization-configuration

<a name="securitylake_DeleteDataLakeOrganizationConfiguration_cli_topic"></a>

The following code example shows how to use delete-data-lake-organization-configuration.

AWS CLI
To stop automatic source collection in member accounts
The following delete-data-lake-organization-configuration example stops the automatic collection of AWS Security Hub findings from new member accounts that join the organization. Only the delegated Security Lake administrator can run this command. It prevents new member accounts from automatically contributing data to the data lake.

```
aws securitylake delete-data-lake-organization-configuration \
    --auto-enable-new-account '{{[{"region":"us-west-2","sources":[{"sourceName":"SH_FINDINGS"}]}]}}'
```
This command produces no output.
For more information, see [Managing multiple accounts with AWS Organizations](https://docs.aws.amazon.com/security-lake/latest/userguide/multi-account-management.html) in the *Amazon Security Lake User Guide*.
+  For API details, see [DeleteDataLakeOrganizationConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securitylake/delete-data-lake-organization-configuration.html) in *AWS CLI Command Reference*.

## delete-data-lake

<a name="securitylake_DeleteDataLake_cli_topic"></a>

The following code example shows how to use delete-data-lake.

AWS CLI
To disable your data lake
The following delete-data-lake example disables your data lake in the specified AWS Regions. In the specified Regions, sources no longer contribute data to the data lake. For a Security Lake deployment utilizing AWS Organizations, only the delegated Security Lake administrator for the organization can disable Security Lake for accounts in the organization.

```
aws securitylake delete-data-lake \
    --regions {{"ap-northeast-1"}} {{"eu-central-1"}}
```
This command produces no output.
For more information, see [Disabling Amazon Security Lake](https://docs.aws.amazon.com/security-lake/latest/userguide/disable-security-lake.html) in the *Amazon Security Lake User Guide*.
+  For API details, see [DeleteDataLake](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securitylake/delete-data-lake.html) in *AWS CLI Command Reference*.

## delete-subscriber-notification

<a name="securitylake_DeleteSubscriberNotification_cli_topic"></a>

The following code example shows how to use delete-subscriber-notification.

AWS CLI
To delete a subscriber notification
The following delete-subscriber-notification example shows how to delete the subscriber notification for specific Security Lake subscriber.

```
aws securitylake delete-subscriber-notification \
    --subscriber-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Subscriber management](https://docs.aws.amazon.com/security-lake/latest/userguide/subscriber-management.html) in the *Amazon Security Lake User Guide*.
+  For API details, see [DeleteSubscriberNotification](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securitylake/delete-subscriber-notification.html) in *AWS CLI Command Reference*.
