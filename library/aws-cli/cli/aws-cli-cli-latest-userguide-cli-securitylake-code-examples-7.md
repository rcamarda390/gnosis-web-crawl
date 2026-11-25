---
title: "Security Lake examples using AWS CLI: delete-subscriber"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securitylake_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Lake examples using AWS CLI: delete-subscriber."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securitylake-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securitylake-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securitylake-code-examples-8.md
---

# Security Lake examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securitylake_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Lake examples using AWS CLI: delete-subscriber.

## delete-subscriber

<a name="securitylake_DeleteSubscriber_cli_topic"></a>

The following code example shows how to use delete-subscriber.

AWS CLI
To delete a subscriber
The following delete-subscriber example shows how to remove a subscriber if you no longer want a subscriber to consume data from Security Lake.

```
aws securitylake delete-subscriber \
    --subscriber-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Subscriber management](https://docs.aws.amazon.com/security-lake/latest/userguide/subscriber-management.html) in the *Amazon Security Lake User Guide*.
+  For API details, see [DeleteSubscriber](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securitylake/delete-subscriber.html) in *AWS CLI Command Reference*.

## get-data-lake-exception-subscription

<a name="securitylake_GetDataLakeExceptionSubscription_cli_topic"></a>

The following code example shows how to use get-data-lake-exception-subscription.

AWS CLI
To get details about an exception subscription
The following get-data-lake-exception-subscription example provides details about a Security Lake exception subscription. In this example, the user of the specified AWS account is notified of errors through SMS delivery. The exception message remains in the account for the specified time period. An exception subscription notifies a Security Lake user about an error through the requester's preferred protocol.

```
aws securitylake get-data-lake-exception-subscription
```
Output:

```
{
    "exceptionTimeToLive": 30,
    "notificationEndpoint": "123456789012",
    "subscriptionProtocol": "sms"
}
```
For more information, see [Troubleshooting data lake status](https://docs.aws.amazon.com/security-lake/latest/userguide/securitylake-data-lake-troubleshoot.html) in the *Amazon Security Lake User Guide*.
+  For API details, see [GetDataLakeExceptionSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securitylake/get-data-lake-exception-subscription.html) in *AWS CLI Command Reference*.

## get-data-lake-organization-configuration

<a name="securitylake_GetDataLakeOrganizationConfiguration_cli_topic"></a>

The following code example shows how to use get-data-lake-organization-configuration.

AWS CLI
To get details about the configuration for new organization accounts
The following get-data-lake-organization-configuration example retrieves details about the source logs that new organization accounts will send after onboarding to Amazon Security Lake.

```
aws securitylake get-data-lake-organization-configuration
```
Output:

```
{
    "autoEnableNewAccount": [
        {
            "region": "us-west-2",
            "sources": [
                {
                    "sourceName": "VPC_FLOW",
                    "sourceVersion": "1.0"
                },
                {
                    "sourceName": "ROUTE53",
                    "sourceVersion": "1.0"
                },
                {
                    "sourceName": "SH_FINDINGS",
                    "sourceVersion": "1.0"
                }
            ]
        }
    ]
}
```
For more information, see [Managing multiple accounts with AWS Organizations](https://docs.aws.amazon.com/security-lake/latest/userguide/multi-account-management.html) in the *Amazon Security Lake User Guide*.
+  For API details, see [GetDataLakeOrganizationConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securitylake/get-data-lake-organization-configuration.html) in *AWS CLI Command Reference*.

## get-data-lake-sources

<a name="securitylake_GetDataLakeSources_cli_topic"></a>

The following code example shows how to use get-data-lake-sources.

AWS CLI
To get the status of log collection
The following get-data-lake-sources example gets a snapshot of log collection for the specified account in the current AWS Region. The account has Amazon Security Lake enabled.

```
aws securitylake get-data-lake-sources \
    --accounts {{"123456789012"}}
```
Output:
