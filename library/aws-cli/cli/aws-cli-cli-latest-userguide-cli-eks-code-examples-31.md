---
title: "Amazon EKS examples using AWS CLI: list-addons"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EKS examples using AWS CLI: list-addons."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-30.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-32.md
---

# Amazon EKS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EKS examples using AWS CLI: list-addons.

## list-addons

<a name="eks_ListAddons_cli_topic"></a>

The following code example shows how to use list-addons.

AWS CLI
To list all the installed add-ons in your Amazon EKS cluster named my-eks-cluster
The following list-addons example lists all the installed add-ons in your Amazon EKS cluster named my-eks-cluster.

```
aws eks list-addons \
    --cluster-name {{my-eks-cluster}}
```
Output:

```
{
    "addons": [
        "kube-proxy",
        "vpc-cni"
    ]
}
```
For more information, see [Amazon EKS add-ons](https://docs.aws.amazon.com/eks/latest/userguide/eks-add-ons.html) in the *Amazon EKS User Guide*.
+  For API details, see [ListAddons](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/eks/list-addons.html) in *AWS CLI Command Reference*.

## list-associated-access-policies

<a name="eks_ListAssociatedAccessPolicies_cli_topic"></a>

The following code example shows how to use list-associated-access-policies.

AWS CLI
To list the access policies associated with an access entry
The following list-associated-access-policies example returns the list of access policies associated with an access entry in the EKS cluster.

```
aws eks list-associated-access-policies \
    --cluster-name {{eks-customer}} \
    --principal-arn {{arn:aws:iam::123456789012:role/Admin}}
```
Output:

```
{
    "associatedAccessPolicies": [
        {
            "policyArn": "arn:aws:eks::aws:cluster-access-policy/AmazonEKSAdminPolicy",
            "accessScope": {
                "type": "cluster",
                "namespaces": []
            },
            "associatedAt": "2025-05-24T17:26:22.935000-05:00",
            "modifiedAt": "2025-05-24T17:26:22.935000-05:00"
        }
    ],
    "clusterName": "eks-customer",
    "principalArn": "arn:aws:iam::123456789012:role/Admin"
}
```
For more information, see [Grant IAM users access to Kubernetes with EKS access entries](https://docs.aws.amazon.com/eks/latest/userguide/access-entries.html) in the *Amazon EKS User Guide*.
+  For API details, see [ListAssociatedAccessPolicies](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/eks/list-associated-access-policies.html) in *AWS CLI Command Reference*.

## list-clusters

<a name="eks_ListClusters_cli_topic"></a>

The following code example shows how to use list-clusters.

AWS CLI
To list all the installed add-ons in your Amazon EKS cluster named my-eks-cluster
The following list-clusters example lists all the installed add-ons in your Amazon EKS cluster named my-eks-cluster.

```
aws eks list-clusters
```
Output:

```
{
    "clusters": [
        "prod",
        "qa",
        "stage",
        "my-eks-cluster"
    ]
}
```
For more information, see [Amazon EKS cluster lifecycle and configuration](https://docs.aws.amazon.com/eks/latest/userguide/clusters.html) in the *Amazon EKS User Guide*.
+  For API details, see [ListClusters](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/eks/list-clusters.html) in *AWS CLI Command Reference*.

## list-fargate-profiles

<a name="eks_ListFargateProfiles_cli_topic"></a>

The following code example shows how to use list-fargate-profiles.

AWS CLI
To list all the fargate profiles in your Amazon EKS cluster named my-eks-cluster
The following list-fargate-profiles example lists all the fargate profiles in your Amazon EKS cluster named my-eks-cluster.

```
aws eks list-fargate-profiles \
    --cluster-name {{my-eks-cluster}}
```
Output:

```
{
    "fargateProfileNames": [
        "my-fargate-profile"
    ]
}
```
For more information, see [Define which Pods use AWS Fargate when launched](https://docs.aws.amazon.com/eks/latest/userguide/fargate-profile.html) in the *Amazon EKS User Guide*.
+  For API details, see [ListFargateProfiles](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/eks/list-fargate-profiles.html) in *AWS CLI Command Reference*.
