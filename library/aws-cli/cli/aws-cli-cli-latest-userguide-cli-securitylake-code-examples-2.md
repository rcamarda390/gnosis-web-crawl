---
title: "Security Lake examples using AWS CLI: create-data-lake-exception-subscription"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securitylake_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Lake examples using AWS CLI: create-data-lake-exception-subscription."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securitylake-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securitylake-code-examples-3.md
---

# Security Lake examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securitylake_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Lake examples using AWS CLI: create-data-lake-exception-subscription.

## create-data-lake-exception-subscription

<a name="securitylake_CreateDataLakeExceptionSubscription_cli_topic"></a>

The following code example shows how to use create-data-lake-exception-subscription.

AWS CLI
To send notifications of Security Lake exceptions
The following create-data-lake-exception-subscription example sends notifications of Security Lake exceptions to the specified account through SMS delivery. The exception message remains for the specified time period.

```
aws securitylake create-data-lake-exception-subscription \
    --notification-endpoint {{"123456789012"}} \
    --exception-time-to-live {{30}} \
    --subscription-protocol {{"sms"}}
```
This command produces no output.
For more information, see [Troubleshooting Amazon Security Lake](https://docs.aws.amazon.com/security-lake/latest/userguide/securitylake-data-lake-troubleshoot.html) in the *Amazon Security Lake User Guide*.
+  For API details, see [CreateDataLakeExceptionSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securitylake/create-data-lake-exception-subscription.html) in *AWS CLI Command Reference*.

## create-data-lake-organization-configuration

<a name="securitylake_CreateDataLakeOrganizationConfiguration_cli_topic"></a>

The following code example shows how to use create-data-lake-organization-configuration.

AWS CLI
To configure Security Lake in new organization accounts
The following create-data-lake-organization-configuration example enables Security Lake and the collection of the specified source events and logs in new organization accounts.

```
aws securitylake create-data-lake-organization-configuration \
    --auto-enable-new-account '{{[{"region":"us-west-2","sources":[{"sourceName":"SH_FINDINGS","sourceVersion": "1.0"}]}]}}'
```
This command produces no output.
For more information, see [Managing multiple accounts with AWS Organizations](https://docs.aws.amazon.com/security-lake/latest/userguide/multi-account-management.html) in the *Amazon Security Lake User Guide*.
+  For API details, see [CreateDataLakeOrganizationConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securitylake/create-data-lake-organization-configuration.html) in *AWS CLI Command Reference*.

## create-data-lake

<a name="securitylake_CreateDataLake_cli_topic"></a>

The following code example shows how to use create-data-lake.

AWS CLI
Example 1: To configure your data lake in multiple Regions
The following create-data-lake example enables Amazon Security Lake in multiple AWS Regions and configures your data lake.

```
aws securitylake create-data-lake \
    --configurations '{{[{"encryptionConfiguration": {"kmsKeyId":"S3_MANAGED_KEY"},"region":"us-east-1","lifecycleConfiguration": {"expiration":{"days":365},"transitions":[{"days":60,"storageClass":"ONEZONE_IA"}]}}, {"encryptionConfiguration": {"kmsKeyId":"S3_MANAGED_KEY"},"region":"us-east-2","lifecycleConfiguration": {"expiration":{"days":365},"transitions":[{"days":60,"storageClass":"ONEZONE_IA"}]}}]}}' \
    --meta-store-manager-role-arn {{"arn:aws:iam:us-east-1:123456789012:role/service-role/AmazonSecurityLakeMetaStoreManager"}}
```
Output:
