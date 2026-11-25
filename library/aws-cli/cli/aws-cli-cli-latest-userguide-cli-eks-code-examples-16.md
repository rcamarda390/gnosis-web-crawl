---
title: "Amazon EKS examples using AWS CLI: delete-pod-identity-association"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EKS examples using AWS CLI: delete-pod-identity-association."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-17.md
---

# Amazon EKS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EKS examples using AWS CLI: delete-pod-identity-association.

## delete-pod-identity-association

<a name="eks_DeletePodIdentityAssociation_cli_topic"></a>

The following code example shows how to use delete-pod-identity-association.

AWS CLI
To delete the EKS Pod Identity association
The following delete-pod-identity-association example deletes the EKS Pod Identity association with association ID a-9njjin9gfghecgocd from the EKS cluster named eks-customer.

```
aws eks delete-pod-identity-association \
    --cluster-name {{eks-customer}} \
    --association-id {{a-9njjin9gfghecgocd}}
```
Output:

```
{
    "association": {
        "clusterName": "eks-customer",
        "namespace": "default",
        "serviceAccount": "default",
        "roleArn": "arn:aws:iam::123456789012:role/s3-role",
        "associationArn": "arn:aws:eks:us-west-2:123456789012:podidentityassociation/eks-customer/a-9njjin9gfghecgocd",
        "associationId": "a-9njjin9gfghecgocd",
        "tags": {
            "Key2": "value2",
            "Key1": "value1"
        },
        "createdAt": "2025-05-24T19:52:14.135000-05:00",
        "modifiedAt": "2025-05-25T21:10:56.923000-05:00"
    }
}
```
For more information, see [Learn how EKS Pod Identity grants pods access to AWS services](https://docs.aws.amazon.com/eks/latest/userguide/pod-identities.html) in the *Amazon EKS User Guide*.
+  For API details, see [DeletePodIdentityAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/eks/delete-pod-identity-association.html) in *AWS CLI Command Reference*.

## deregister-cluster

<a name="eks_DeregisterCluster_cli_topic"></a>

The following code example shows how to use deregister-cluster.

AWS CLI
To deregisters a connected cluster to remove it from the Amazon EKS control plane
The following deregister-cluster example deregisters a connected cluster to remove it from the Amazon EKS control plane.

```
aws eks deregister-cluster \
    --name {{my-eks-anywhere-cluster}}
```
Output:

```
{
    "cluster": {
        "name": "my-eks-anywhere-cluster",
        "arn": "arn:aws:eks:us-west-2:123456789012:cluster/my-eks-anywhere-cluster",
        "createdAt": "2024-04-12T12:38:37.561000-04:00",
        "status": "DELETING",
        "tags": {},
        "connectorConfig": {
            "activationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "activationExpiry": "2024-04-15T12:38:37.082000-04:00",
            "provider": "EKS_ANYWHERE",
            "roleArn": "arn:aws:iam::123456789012:role/AmazonEKSConnectorAgentRole"
        }
    }
}
```
For more information, see [Deregistering a cluster](https://docs.aws.amazon.com/eks/latest/userguide/deregister-connected-cluster.html) in the *Amazon EKS User Guide*.
+  For API details, see [DeregisterCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/eks/deregister-cluster.html) in *AWS CLI Command Reference*.
