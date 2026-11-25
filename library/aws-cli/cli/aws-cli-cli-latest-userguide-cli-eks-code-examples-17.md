---
title: "Amazon EKS examples using AWS CLI: describe-access-entry"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EKS examples using AWS CLI: describe-access-entry."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-16.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-18.md
---

# Amazon EKS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EKS examples using AWS CLI: describe-access-entry.

## describe-access-entry

<a name="eks_DescribeAccessEntry_cli_topic"></a>

The following code example shows how to use describe-access-entry.

AWS CLI
To describe the access entry for EKS cluster
The following describe-access-entry example describes an access entry for the EKS cluster.

```
aws eks describe-access-entry \
    --cluster-name {{eks-customer}} \
    --principal-arn {{arn:aws:iam::123456789012:user/eks-admin-user}}
```
Output:

```
{
    "accessEntry": {
        "clusterName": "eks-customer",
        "principalArn": "arn:aws:iam::123456789012:user/eks-admin-user",
        "kubernetesGroups": [],
        "accessEntryArn": "arn:aws:eks:us-west-2:123456789012:access-entry/eks-customer/user/123456789012/eks-admin-user/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "createdAt": "2025-04-14T22:45:48.097000-05:00",
        "modifiedAt": "2025-04-14T22:45:48.097000-05:00",
        "tags": {},
        "username": "arn:aws:iam::123456789012:user/eks-admin-user",
        "type": "STANDARD"
    }
}
```
For more information, see [Grant IAM users access to Kubernetes with EKS access entries](https://docs.aws.amazon.com/eks/latest/userguide/access-entries.html) in the *Amazon EKS User Guide*.
+  For API details, see [DescribeAccessEntry](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/eks/describe-access-entry.html) in *AWS CLI Command Reference*.

## describe-addon-configuration

<a name="eks_DescribeAddonConfiguration_cli_topic"></a>

The following code example shows how to use describe-addon-configuration.

AWS CLI
Example 1: To describe the configuration options available when creating or updating Amazon vpc-cni AddOns
The following describe-addon-configuration example returns the all the available configuration schema you use when an add-on is created or updated for vpc-cni add-on with respective version.

```
aws eks describe-addon-configuration \
    --addon-name {{vpc-cni}} \
    --addon-version {{v1.15.1-eksbuild.1}}
```
Output:
