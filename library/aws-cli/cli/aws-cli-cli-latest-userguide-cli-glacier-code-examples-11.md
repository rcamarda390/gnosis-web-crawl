---
title: "Amazon Glacier examples using AWS CLI: set-data-retrieval-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_glacier_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Glacier examples using AWS CLI: set-data-retrieval-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glacier-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glacier-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glacier-code-examples-12.md
---

# Amazon Glacier examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_glacier_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Glacier examples using AWS CLI: set-data-retrieval-policy.

## set-data-retrieval-policy

<a name="glacier_SetDataRetrievalPolicy_cli_topic"></a>

The following code example shows how to use set-data-retrieval-policy.

AWS CLI
To set the data retrieval policy for an account
The following set-data-retrieval-policy example configures a data retrieval policy for the in-use account.

```
aws glacier set{{-}}data-retrieval-policy \
    --account-id - \
    --policy {{file://data-retrieval-policy.json}}
```
This command produces no output.
data-retrieval-policy.json is a JSON file in the current folder that specifies a data retrieval policy.
Contents of data-retrieval-policy.json:

```
{
    "Rules": [
        {
            "Strategy": "BytesPerHour",
            "BytesPerHour": 10737418240
        }
    ]
}
```
Amazon Glacier requires an account ID argument when performing operations, but you can use a hyphen to specify the in-use account.
The following set-data-retrieval-policy example sets the data retrieval policy to FreeTier using inline JSON.

```
aws glacier set{{-}}data-retrieval-policy \
    --account-id - \
    --policy '{{{"Rules":[{"Strategy":"FreeTier"}]}}}'
```
For more information, see [Amazon Glacier Data Retrieval Policies](https://docs.aws.amazon.com/amazonglacier/latest/dev/data-retrieval-policy.html) in the *Amazon Glacier Developer Guide*.
+  For API details, see [SetDataRetrievalPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/set-data-retrieval-policy.html) in *AWS CLI Command Reference*.

## set-vault-access-policy

<a name="glacier_SetVaultAccessPolicy_cli_topic"></a>

The following code example shows how to use set-vault-access-policy.

AWS CLI
To set the access policy of a vault
The following set-vault-access-policy example attaches a permission policy to the specified vault.

```
aws glacier set-vault-access-policy \
    --account-id {{123456789111}} \
    --vault-name {{example_vault}} \
    --policy '{{{"Policy": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789222:root\"},\"Action\":\"glacier:ListJobs\",\"Resource\":\"arn:aws:glacier:us-west-2:123456789111:vaults/example_vault\"},{\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789222:root\"},\"Action\":\"glacier:UploadArchive\",\"Resource\":\"arn:aws:glacier:us-west-2:123456789111:vaults/example_vault\"}]}"}}}'
```
This command produces no output.
For more information, see [Vault Access Policies](https://docs.aws.amazon.com/amazonglacier/latest/dev/vault-access-policy.html) in the *Amazon Glacier Developer Guide*.
+  For API details, see [SetVaultAccessPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/set-vault-access-policy.html) in *AWS CLI Command Reference*.

## set-vault-notifications

<a name="glacier_SetVaultNotifications_cli_topic"></a>

The following code example shows how to use set-vault-notifications.

AWS CLI
To configure SNS notifications for a vault
The following set-vault-notifications example configures SNS notifications for a vault named my-vault.

```
aws glacier set{{-}}vault-notifications \
    --account-id - \
    --vault-name {{my-vault}} \
    --vault-notification-config {{file://notificationconfig.json}}
```
This command produces no output.
notificationconfig.json is a JSON file in the current folder that specifies an SNS topic and the events to publish.
Contents of notificationconfig.json:

```
{
    "SNSTopic": "arn:aws:sns:us-west-2:0123456789012:my-vault",
    "Events": ["ArchiveRetrievalCompleted", "InventoryRetrievalCompleted"]
}
```
Amazon Glacier requires an account ID argument when performing operations, but you can use a hyphen to specify the in-use account.
For more information, see [Configuring Vault Notifications Using the AWS Command Line Interface](https://docs.aws.amazon.com/amazonglacier/latest/dev/configuring-notifications-cli.html) in the *Amazon Glacier Developer Guide*.
+  For API details, see [SetVaultNotifications](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/set-vault-notifications.html) in *AWS CLI Command Reference*.
