---
title: "Amazon EKS examples using AWS CLI: list-tags-for-resource (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EKS examples using AWS CLI: list-tags-for-resource (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-34.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-36.md
---

# Amazon EKS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EKS examples using AWS CLI: list-tags-for-resource (cont. 2).

## list-tags-for-resource (cont. 2)

```
{
    "tags": {
        "eks-fargate-profile-key-2": "value-2",
        "eks-fargate-profile-key-1": "value-1"
    }
}
```
For more information, see [Organize Amazon EKS resources with tags](https://docs.aws.amazon.com/eks/latest/userguide/eks-using-tags.html) in the *Amazon EKS User Guide*.
Example 4: To list all the tags for an Amazon EKS Add-on ARN
The following list-tags-for-resource example lists all the tags for an Amazon EKS Add-on ARN.

```
aws eks list-tags-for-resource \
    --resource-arn {{arn:aws:eks:us-west-2:123456789012:addon/my-eks-cluster/vpc-cni/a1b2c3d4-5678-90ab-cdef-EXAMPLE55555}}
```
Output:

```
{
    "tags": {
        "eks-addon-key-2": "value-2",
        "eks-addon-key-1": "value-1"
    }
}
```
For more information, see [Organize Amazon EKS resources with tags](https://docs.aws.amazon.com/eks/latest/userguide/eks-using-tags.html) in the *Amazon EKS User Guide*.
Example 5: To list all the tags for an Amazon EKS OIDC identity provider ARN
The following list-tags-for-resource example lists all the tags for an Amazon EKS OIDC identity provider ARN.

```
aws eks list-tags-for-resource \
    --resource-arn {{arn:aws:eks:us-west-2:123456789012:identityproviderconfig/my-eks-cluster/oidc/my-identity-provider/a1b2c3d4-5678-90ab-cdef-EXAMPLE66666}}
```
Output:

```
{
    "tags": {
        "my-identity-provider": "test"
    }
}
```
For more information, see [Organize Amazon EKS resources with tags](https://docs.aws.amazon.com/eks/latest/userguide/eks-using-tags.html) in the *Amazon EKS User Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/eks/list-tags-for-resource.html) in *AWS CLI Command Reference*.

## list-updates

<a name="eks_ListUpdates_cli_topic"></a>

The following code example shows how to use list-updates.

AWS CLI
Example 1: To list the updates for a cluster
The following list-updates example lists the current updates for a cluster named example in your default region.

```
aws eks list-updates \
    --name {{example}}
```
Output:

```
{
    "updateIds": [
        "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
    ]
}
```
Example 2: To list all the update IDs for an Amazon EKS Node group
The following list-updates example lists all the update IDs for an Amazon EKS Node group.

```
aws eks list-updates \
    --name {{my-eks-cluster}} \
    --nodegroup-name {{my-eks-managed-node-group}}
```
Output:

```
{
    "updateIds": [
        "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
    ]
}
```
Example 3: To list all the update IDs for an Amazon EKS add-on
The following list-updates example lists all the update IDs for an Amazon EKS Add-on.

```
aws eks list-updates \
    --name {{my-eks-cluster}} \
    --addon-name {{vpc-cni}}
```
Output:

```
{
    "updateIds": [
        "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
    ]
}
```
For more information, see [Update existing cluster to new Kubernetes version](https://docs.aws.amazon.com/eks/latest/userguide/update-cluster.html) in the *Amazon EKS User Guide*.
+  For API details, see [ListUpdates](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/eks/list-updates.html) in *AWS CLI Command Reference*.
