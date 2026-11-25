---
title: "Amazon Kendra examples using AWS CLI: update-index"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kendra_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Kendra examples using AWS CLI: update-index."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kendra-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kendra-code-examples-5.md
---

# Amazon Kendra examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kendra_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Kendra examples using AWS CLI: update-index.

## update-index

<a name="kendra_UpdateIndex_cli_topic"></a>

The following code example shows how to use update-index.

AWS CLI
To update an Amazon Kendra index
The following update-index example updates the configuration of an Amazon Kendra index. If the action is successful, the service either sends back no output, the HTTP status code 200, or the AWS CLI return code 0. You can use describe-index to view the configuration and status of an index.

```
aws kendra update-index \
    --id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --name {{"new name for Enterprise Edition index 1"}} \
    --description {{"new description for Enterprise Edition index 1"}} \
    --role-arn {{arn:aws:iam::my-account-id:role/KendraNewRoleForEnterpriseIndex}} \
    --capacity-units '{{{"QueryCapacityUnits": 2, "StorageCapacityUnits": 1}}}' \
    --document-metadata-configuration-updates '{{[{"Name": "_document_title", "Type": "STRING_VALUE", "Relevance": {"Importance": 6}}, {"Name": "_last_updated_at", "Type": "DATE_VALUE", "Relevance": {"Importance": 8}}]}}' \
    --user-context-policy {{"USER_TOKEN"}} \
    --user-token-configurations '{{[{"JsonTokenTypeConfiguration": {"GroupAttributeField": "groupNameField", "UserNameAttributeField": "userNameField"}}]}}'
```
This command produces no output.
For more information, see [Getting started with an Amazon Kendra index and data source connector](https://docs.aws.amazon.com/kendra/latest/dg/getting-started.html) in the *Amazon Kendra Developer Guide*.
+  For API details, see [UpdateIndex](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kendra/update-index.html) in *AWS CLI Command Reference*.
