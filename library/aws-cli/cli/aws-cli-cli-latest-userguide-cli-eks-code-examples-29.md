---
title: "Amazon EKS examples using AWS CLI: get-token"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EKS examples using AWS CLI: get-token."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-28.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-30.md
---

# Amazon EKS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EKS examples using AWS CLI: get-token.

## get-token

<a name="eks_GetToken_cli_topic"></a>

The following code example shows how to use get-token.

AWS CLI
Example 1: To get an authentication token for an Amazon EKS Cluster named my-eks-cluster
The following get-token example gets an authentication token for an Amazon EKS Cluster named my-eks-cluster.

```
aws eks get-token \
    --cluster-name {{my-eks-cluster}}
```
Output:

```
{
    "kind": "ExecCredential",
    "apiVersion": "client.authentication.k8s.io/v1beta1",
    "spec": {},
    "status": {
        "expirationTimestamp": "2024-04-11T20:59:56Z",
        "token": "k8s-aws-v1.EXAMPLE_TOKEN_DATA_STRING..."
    }
}
```
For more information, see [Connect kubectl to an EKS cluster by creating a kubeconfig file](https://docs.aws.amazon.com/eks/latest/userguide/create-kubeconfig.html) in the *Amazon EKS User Guide*.
Example 2: To get an authentication token for an Amazon EKS Cluster named my-eks-cluster by assuming a role ARN for credentials when signing the token
The following get-token example gets an authentication token for an Amazon EKS Cluster named my-eks-cluster by assuming this roleARN for credentials when signing the token.

```
aws eks get-token \
    --cluster-name {{my-eks-cluster}} \
    --role-arn {{arn:aws:iam::123456789012:role/eksctl-EKS-Linux-Cluster-v1-24-cluster-ServiceRole-j1k7AfTIQtnM}}
```
Output:

```
{
    "kind": "ExecCredential",
    "apiVersion": "client.authentication.k8s.io/v1beta1",
    "spec": {},
    "status": {
        "expirationTimestamp": "2024-04-11T21:05:26Z",
        "token": "k8s-aws-v1.EXAMPLE_TOKEN_DATA_STRING..."
    }
}
```
For more information, see [Connect kubectl to an EKS cluster by creating a kubeconfig file](https://docs.aws.amazon.com/eks/latest/userguide/create-kubeconfig.html) in the *Amazon EKS User Guide*.
+  For API details, see [GetToken](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/eks/get-token.html) in *AWS CLI Command Reference*.

## list-access-entries

<a name="eks_ListAccessEntries_cli_topic"></a>

The following code example shows how to use list-access-entries.

AWS CLI
To list the access entries for an EKS cluster
The following list-access-entries example returns the list of access entries associated with the EKS cluster eks-customer.

```
aws eks list-access-entries \
    --cluster-name {{eks-customer}}
```
Output:

```
{
    "accessEntries": [
        "arn:aws:iam::123456789012:role/Admin",
        "arn:aws:iam::123456789012:role/admin-test-ip",
        "arn:aws:iam::123456789012:role/assume-worker-node-role",
        "arn:aws:iam::123456789012:user/eks-admin-user"
    ]
}
```
For more information, see [Grant IAM users access to Kubernetes with EKS access entries](https://docs.aws.amazon.com/eks/latest/userguide/access-entries.html) in the *Amazon EKS User Guide*.
+  For API details, see [ListAccessEntries](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/eks/list-access-entries.html) in *AWS CLI Command Reference*.

## list-access-policies

<a name="eks_ListAccessPolicies_cli_topic"></a>

The following code example shows how to use list-access-policies.

AWS CLI
To list all available access policies
The following list-access-policies example returns the list of all available access policies.

```
aws eks list-access-policies
```
Output:
