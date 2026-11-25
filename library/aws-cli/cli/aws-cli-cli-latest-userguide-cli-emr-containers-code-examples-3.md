---
title: "Amazon EMR on EKS examples using AWS CLI: update-role-trust-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr-containers_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EMR on EKS examples using AWS CLI: update-role-trust-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-containers-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-containers-code-examples-2.md
---

# Amazon EMR on EKS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr-containers_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EMR on EKS examples using AWS CLI: update-role-trust-policy.

## update-role-trust-policy

<a name="emr-containers_UpdateRoleTrustPolicy_cli_topic"></a>

The following code example shows how to use update-role-trust-policy.

AWS CLI
To update the trust policy of an IAM Role to be used with Amazon EMR on EKS
The following update-role-trust-policy example updates the trust policy of a role named example\_iam\_role such that it can be used with Amazon EMR on EKS with example\_namespace namespace from an EKS cluster named example\_cluster.

```
aws emr-containers update-role-trust-policy \
    --cluster-name {{example_cluster}} \
    --namespace {{example_namespace}} \
    --role-name {{example_iam_role}}
```
If the trust policy has already been updated, the command displays the following output.
Output:

```
Trust policy statement already exists for role example_iam_role. No changes were made!
```
If the trust policy has not been updated yet, the command displays the following output.
Output:

```
Successfully updated trust policy of role example_iam_role.
```
For more information, see [Update the trust policy of the job execution role](https://docs.aws.amazon.com/emr/latest/EMR-on-EKS-DevelopmentGuide/setting-up-trust-policy.html) in the *Amazon EMR on EKS Development Guide*.
+  For API details, see [UpdateRoleTrustPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/emr-containers/update-role-trust-policy.html) in *AWS CLI Command Reference*.
