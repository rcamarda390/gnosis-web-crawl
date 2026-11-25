---
title: "Amazon Kendra examples using AWS CLI: create-index"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kendra_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Kendra examples using AWS CLI: create-index."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kendra-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kendra-code-examples-3.md
---

# Amazon Kendra examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kendra_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Kendra examples using AWS CLI: create-index.

## create-index

<a name="kendra_CreateIndex_cli_topic"></a>

The following code example shows how to use create-index.

AWS CLI
To create an Amazon Kendra index
The following create-index example creates and configures an Amazon Kendra index. You can use describe-index to view the status of an index, and read any error messages if the status shows an index "FAILED" to completely create.

```
aws kendra create-index \
    --name {{"example index 1"}} \
    --description {{"Example index 1 contains the first set of example documents"}} \
    --tags '{{[{"Key": "test resources", "Value": "kendra"}, {"Key": "test resources", "Value": "aws"}]}}' \
    --role-arn {{"arn:aws:iam::my-account-id:role/KendraRoleForExampleIndex"}} \
    --edition {{"DEVELOPER_EDITION"}} \
    --server-side-encryption-configuration '{{{"KmsKeyId": "my-kms-key-id"}}}' \
    --user-context-policy {{"USER_TOKEN"}} \
    --user-token-configurations '{{{"JsonTokenTypeConfiguration": {"GroupAttributeField": "groupNameField", "UserNameAttributeField": "userNameField"}}}}'
```
Output:

```
{
    "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Getting started with an Amazon Kendra index and data source connector](https://docs.aws.amazon.com/kendra/latest/dg/getting-started.html) in the *Amazon Kendra Developer Guide*.
+  For API details, see [CreateIndex](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kendra/create-index.html) in *AWS CLI Command Reference*.

## describe-data-source

<a name="kendra_DescribeDataSource_cli_topic"></a>

The following code example shows how to use describe-data-source.

AWS CLI
To get information about an Amazon Kendra data source connector
The following describe-data-source example gets information about an Amazon Kendra data source connector. You can view the configuration of a data source connector, and read any error messages if the status shows a data source connector "FAILED" to completely create.

```
aws kendra describe-data-source \
    --id {{exampledatasource1}} \
    --index-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:
