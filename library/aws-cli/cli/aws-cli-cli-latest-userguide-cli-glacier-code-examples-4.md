---
title: "Amazon Glacier examples using AWS CLI: describe-job"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_glacier_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Glacier examples using AWS CLI: describe-job."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glacier-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glacier-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glacier-code-examples-5.md
---

# Amazon Glacier examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_glacier_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Glacier examples using AWS CLI: describe-job.

## describe-job

<a name="glacier_DescribeJob_cli_topic"></a>

The following code example shows how to use describe-job.

AWS CLI
To describe a job
The following describe-job example retrieves information about an inventory retrieval job on a vault named my-vault.

```
aws glacier describe{{-}}job \
    --account-id - \
    --vault-name {{my-vault}} \
    --job-id {{zbxcm3Z_3z5UkoroF7SuZKrxgGoDc3RloGduS7Eg-RO47Yc6FxsdGBgf_Q2DK5Ejh18CnTS5XW4_XqlNHS61dsO4CnMW}}
```
Output:

```
{
    "InventoryRetrievalParameters": {
        "Format": "JSON"
    },
    "VaultARN": "arn:aws:glacier:us-west-2:0123456789012:vaults/my-vault",
    "Completed": false,
    "JobId": "zbxcm3Z_3z5UkoroF7SuZKrxgGoDc3RloGduS7Eg-RO47Yc6FxsdGBgf_Q2DK5Ejh18CnTS5XW4_XqlNHS61dsO4CnMW",
    "Action": "InventoryRetrieval",
    "CreationDate": "2015-07-17T20:23:41.616Z",
    "StatusCode": "InProgress"
}
```
The job ID can be found in the output of aws glacier initiate-job and aws glacier list-jobs. Amazon Glacier requires an account ID argument when performing operations, but you can use a hyphen to specify the in-use account.
For more information, see [Downloading a Vault Inventory in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/vault-inventory.html) in the *Amazon Glacier Developer Guide*.
+  For API details, see [DescribeJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/describe-job.html) in *AWS CLI Command Reference*.

## describe-vault

<a name="glacier_DescribeVault_cli_topic"></a>

The following code example shows how to use describe-vault.

AWS CLI
To describe a vault
The following describe-vault example retrieves data about a vault named my-vault.

```
aws glacier describe-vault \
    --vault-name {{my-vault}} \
    {{-}}-account-id -
```
Output:

```
{
    "VaultARN": "arn:aws:glacier:us-west-2:123456789012:vaults/my-vault",
    "VaultName": "my-vault",
    "CreationDate": "2015-07-17T19:22:31.123Z",
    "LastInventoryDate": "2015-07-18T03:41:12.456Z",
    "NumberOfArchives": 1,
    "SizeInBytes": 3178496
}
```
Amazon Glacier requires an account ID argument when performing operations, but you can use a hyphen to specify the in-use account.
For more information, see [Retrieving Vault Metadata in Amazon Glacier Using the AWS Command Line Interface](https://docs.aws.amazon.com/amazonglacier/latest/dev/retrieving-vault-info-cli.html) in the *Amazon Glacier Developer Guide*.
+  For API details, see [DescribeVault](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/describe-vault.html) in *AWS CLI Command Reference*.

## get-data-retrieval-policy

<a name="glacier_GetDataRetrievalPolicy_cli_topic"></a>

The following code example shows how to use get-data-retrieval-policy.

AWS CLI
To get the data retrieval policy for an account
The following get-data-retrieval-policy example gets the data retrieval policy for the in-use account.

```
aws glacier get{{-}}data-retrieval-policy \
    --account-id -
```
Output:

```
{
    "Policy": {
        "Rules": [
            {
                "BytesPerHour": 10737418240,
                "Strategy": "BytesPerHour"
            }
        ]
    }
}
```
Amazon Glacier requires an account ID argument when performing operations, but you can use a hyphen to specify the in-use account.
For more information, see [Amazon Glacier Data Retrieval Policies](https://docs.aws.amazon.com/amazonglacier/latest/dev/data-retrieval-policy.html) in the *Amazon Glacier Developer Guide*.
+  For API details, see [GetDataRetrievalPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/get-data-retrieval-policy.html) in *AWS CLI Command Reference*.
