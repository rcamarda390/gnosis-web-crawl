---
title: "AWS KMS examples using AWS CLI: list-keys"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS KMS examples using AWS CLI: list-keys."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-25.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-27.md
---

# AWS KMS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS KMS examples using AWS CLI: list-keys.

## list-keys

<a name="kms_ListKeys_cli_topic"></a>

The following code example shows how to use list-keys.

AWS CLI
To get the KMS keys in an account and Region
The following list-keys example gets the KMS keys in an account and Region. This command returns both AWS managed keys and customer managed keys.

```
aws kms list-keys
```
Output:

```
{
    "Keys": [
        {
            "KeyArn": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "KeyId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
        },
        {
            "KeyArn": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "KeyId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
        },
        {
            "KeyArn": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "KeyId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
        }
    ]
}
```
For more information, see [Viewing Keys](https://docs.aws.amazon.com/kms/latest/developerguide/viewing-keys.html) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [ListKeys](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/list-keys.html) in *AWS CLI Command Reference*.

## list-resource-tags

<a name="kms_ListResourceTags_cli_topic"></a>

The following code example shows how to use list-resource-tags.

AWS CLI
To get the tags on a KMS key
The following list-resource-tags example gets the tags for a KMS key. To add or replace resource tags on KMS keys, use the tag-resource command. The output shows that this KMS key has two resource tags, each of which has a key and value.
To specify the KMS key, use the key-id parameter. This example uses a key ID value, but you can use a key ID or key ARN in this command.

```
aws kms list-resource-tags \
    --key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "Tags": [
    {
        "TagKey": "Dept",
        "TagValue": "IT"
    },
    {
        "TagKey": "Purpose",
        "TagValue": "Test"
    }
    ],
    "Truncated": false
}
```
For more information about using tags in AWS KMS, see [Tagging keys](https://docs.aws.amazon.com/kms/latest/developerguide/tagging-keys.html) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [ListResourceTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/list-resource-tags.html) in *AWS CLI Command Reference*.

## list-retirable-grants

<a name="kms_ListRetirableGrants_cli_topic"></a>

The following code example shows how to use list-retirable-grants.

AWS CLI
To view the grants that a principal can retire
The following list-retirable-grants example displays all of the grants that the ExampleAdmin user can retire on the KMS keys in an AWS account and Region. You can use a command like this one to view the grants that any account principal can retire on KMS keys in the AWS account and Region.
The value of the required retiring-principal parameter must be the Amazon Resource Name (ARN) of an account, user, or role.
You cannot specify a service for the value of retiring-principal in this command, even though a service can be the retiring principal. To find the grants in which a particular service is the retiring principal, use the list-grants command.
The output shows that ExampleAdmin user has permission to retire grants on two different KMS keys in the account and region. In addition to the retiring principal, the account has permission to retire any grant in the account.

```
aws kms list-retirable-grants \
    --retiring-principal {{arn:aws:iam::123456789012:user/ExampleAdmin}}
```
Output:
