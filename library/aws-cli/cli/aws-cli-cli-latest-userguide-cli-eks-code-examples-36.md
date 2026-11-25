---
title: "Amazon EKS examples using AWS CLI: register-cluster"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EKS examples using AWS CLI: register-cluster."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-35.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-37.md
---

# Amazon EKS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EKS examples using AWS CLI: register-cluster.

## register-cluster

<a name="eks_RegisterCluster_cli_topic"></a>

The following code example shows how to use register-cluster.

AWS CLI
Example 1: To register an external EKS\_ANYWHERE Kubernetes cluster to Amazon EKS
The following register-cluster example registers an external EKS\_ANYWHERE Kubernetes cluster to Amazon EKS.

```
aws eks register-cluster \
    --name {{my-eks-anywhere-cluster}} \
    --connector-config '{{roleArn=arn:aws:iam::123456789012:role/AmazonEKSConnectorAgentRole,provider=EKS_ANYWHERE}}'
```
Output:

```
{
    "cluster": {
        "name": "my-eks-anywhere-cluster",
        "arn": "arn:aws:eks:us-west-2:123456789012:cluster/my-eks-anywhere-cluster",
        "createdAt": "2024-04-12T12:38:37.561000-04:00",
        "status": "PENDING",
        "tags": {},
        "connectorConfig": {
            "activationId": "xxxxxxxxACTIVATION_IDxxxxxxxx",
            "activationCode": "xxxxxxxxACTIVATION_CODExxxxxxxx",
            "activationExpiry": "2024-04-15T12:38:37.082000-04:00",
            "provider": "EKS_ANYWHERE",
            "roleArn": "arn:aws:iam::123456789012:role/AmazonEKSConnectorAgentRole"
        }
    }
}
```
For more information, see [Connecting an external cluster](https://docs.aws.amazon.com/eks/latest/userguide/connecting-cluster.html) in the *Amazon EKS User Guide*.
Example 2: To register any external Kubernetes cluster to Amazon EKS
The following register-cluster example registers an external EKS\_ANYWHERE Kubernetes cluster to Amazon EKS.

```
aws eks register-cluster \
    --name {{my-eks-anywhere-cluster}} \
    --connector-config '{{roleArn=arn:aws:iam::123456789012:role/AmazonEKSConnectorAgentRole,provider=OTHER}}'
```
Output:

## register-cluster (cont. 1)

```
{
    "cluster": {
        "name": "my-onprem-k8s-cluster",
        "arn": "arn:aws:eks:us-west-2:123456789012:cluster/my-onprem-k8s-cluster",
        "createdAt": "2024-04-12T12:42:10.861000-04:00",
        "status": "PENDING",
        "tags": {},
        "connectorConfig": {
            "activationId": "xxxxxxxxACTIVATION_IDxxxxxxxx",
            "activationCode": "xxxxxxxxACTIVATION_CODExxxxxxxx",
            "activationExpiry": "2024-04-15T12:42:10.339000-04:00",
            "provider": "OTHER",
            "roleArn": "arn:aws:iam::123456789012:role/AmazonEKSConnectorAgentRole"
        }
    }
}
```
For more information, see [Connecting an external cluster](https://docs.aws.amazon.com/eks/latest/userguide/connecting-cluster.html) in the *Amazon EKS User Guide*.
+  For API details, see [RegisterCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/eks/register-cluster.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="eks_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
Example 1: To add the specified tags to an Amazon EKS Cluster
The following tag-resource example adds the specified tags to an Amazon EKS Cluster.

```
aws eks tag-resource \
    --resource-arn {{arn:aws:eks:us-west-2:123456789012:cluster/my-eks-cluster}} \
    --tags '{{my-eks-cluster-test-1=test-value-1,my-eks-cluster-dev-1=dev-value-2}}'
```
This command produces no output.
For more information, see [Organize Amazon EKS resources with tags](https://docs.aws.amazon.com/eks/latest/userguide/eks-using-tags.html) in the *Amazon EKS User Guide*.
Example 2: To add the specified tags to an Amazon EKS Node group
The following tag-resource example adds the specified tags to an Amazon EKS Node group.

```
aws eks tag-resource \
    --resource-arn {{arn:aws:eks:us-west-2:123456789012:nodegroup/my-eks-cluster/my-eks-managed-node-group/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --tags '{{my-eks-nodegroup-test-1=test-value-1,my-eks-nodegroup-dev-1=dev-value-2}}'
```
This command produces no output.
For more information, see [Organize Amazon EKS resources with tags](https://docs.aws.amazon.com/eks/latest/userguide/eks-using-tags.html) in the *Amazon EKS User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/eks/tag-resource.html) in *AWS CLI Command Reference*.
