---
title: "Amazon EKS examples using AWS CLI: untag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EKS examples using AWS CLI: untag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-36.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-38.md
---

# Amazon EKS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EKS examples using AWS CLI: untag-resource.

## untag-resource

<a name="eks_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
Example 1: To deletes the specified tags from an Amazon EKS Cluster
The following untag-resource example deletes the specified tags from an Amazon EKS Cluster.

```
aws eks untag-resource \
    --resource-arn {{arn:aws:eks:us-west-2:123456789012:cluster/my-eks-cluster}} \
    --tag-keys {{"my-eks-cluster-test-1"}} {{"my-eks-cluster-dev-1"}}
```
This command produces no output.
For more information, see [Organize Amazon EKS resources with tags](https://docs.aws.amazon.com/eks/latest/userguide/eks-using-tags.html) in the *Amazon EKS User Guide*.
Example 2: To deletes the specified tags from an Amazon EKS Node group
The following untag-resource example deletes the specified tags from an Amazon EKS Node group.

```
aws eks untag-resource \
    --resource-arn {{arn:aws:eks:us-west-2:123456789012:nodegroup/my-eks-cluster/my-eks-managed-node-group/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --tag-keys {{"my-eks-nodegroup-test-1"}} {{"my-eks-nodegroup-dev-1"}}
```
This command produces no output.
For more information, see [Organize Amazon EKS resources with tags](https://docs.aws.amazon.com/eks/latest/userguide/eks-using-tags.html) in the *Amazon EKS User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/eks/untag-resource.html) in *AWS CLI Command Reference*.

## update-access-entry

<a name="eks_UpdateAccessEntry_cli_topic"></a>

The following code example shows how to use update-access-entry.

AWS CLI
To update an access entry for an EKS cluster
The following update-access-entry example updates an access entry for the EKS cluster by adding the Kubernetes group tester.

```
aws eks update-access-entry \
    --cluster-name {{eks-customer}} \
    --principal-arn {{arn:aws:iam::123456789012:role/Admin}} \
    --kubernetes-groups {{tester}}
```
Output:

```
{
    "accessEntry": {
        "clusterName": "eks-customer",
        "principalArn": "arn:aws:iam::123456789012:role/Admin",
        "kubernetesGroups": [
            "tester"
        ],
        "accessEntryArn": "arn:aws:eks:us-west-2:123456789012:access-entry/eks-customer/role/123456789012/Admin/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "createdAt": "2025-05-24T11:02:04.432000-05:00",
        "modifiedAt": "2025-05-24T17:08:01.608000-05:00",
        "tags": {},
        "username": "arn:aws:sts::123456789012:assumed-role/Admin/{{SessionName}}",
        "type": "STANDARD"
    }
}
```
For more information, see [Update access entries](https://docs.aws.amazon.com/eks/latest/userguide/updating-access-entries.html) in the *Amazon EKS User Guide*.
+  For API details, see [UpdateAccessEntry](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/eks/update-access-entry.html) in *AWS CLI Command Reference*.
