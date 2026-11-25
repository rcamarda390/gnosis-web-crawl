---
title: "Amazon Redshift examples using AWS CLI: create-tags"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Redshift examples using AWS CLI: create-tags."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-9.md
---

# Amazon Redshift examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Redshift examples using AWS CLI: create-tags.

## create-tags

<a name="redshift_CreateTags_cli_topic"></a>

The following code example shows how to use create-tags.

AWS CLI
To create tags for a cluster
The following create-tags example adds the specified tag key/value pair to the specified cluster.

```
aws redshift create-tags \
    --resource-name {{arn:aws:redshift:us-west-2:123456789012:cluster:mycluster}} \
    --tags "Key"="mytags","Value"="tag1"
```
This command produces no output.
For more information, see [Tagging Resources in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/amazon-redshift-tagging.html) in the *Amazon Redshift Cluster Management Guide*.
+  For API details, see [CreateTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/create-tags.html) in *AWS CLI Command Reference*.

## delete-cluster-parameter-group

<a name="redshift_DeleteClusterParameterGroup_cli_topic"></a>

The following code example shows how to use delete-cluster-parameter-group.

AWS CLI
To delete a cluster parameter group
The following delete-cluster-parameter-group example deletes a cluster parameter group.

```
aws redshift delete-cluster-parameter-group \
    --parameter-group-name {{myclusterparametergroup}}
```
This command produces no output.
For more information, see [Amazon Redshift parameter groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-parameter-groups.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [DeleteClusterParameterGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/delete-cluster-parameter-group.html) in *AWS CLI Command Reference*.

## delete-cluster-security-group

<a name="redshift_DeleteClusterSecurityGroup_cli_topic"></a>

The following code example shows how to use delete-cluster-security-group.

AWS CLI
To delete a cluster security group
The following delete-cluster-security-group example deletes a cluster security group.

```
aws redshift delete-cluster-security-group \
    --cluster-security-group-name {{mysecuritygroup}}
```
This command produces no output.
For more information, see [Infrastructure security in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/security-network-isolation.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [DeleteClusterSecurityGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/delete-cluster-security-group.html) in *AWS CLI Command Reference*.
