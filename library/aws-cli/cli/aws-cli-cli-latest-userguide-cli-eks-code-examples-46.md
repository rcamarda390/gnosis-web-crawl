---
title: "Amazon EKS examples using AWS CLI: update-pod-identity-association"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EKS examples using AWS CLI: update-pod-identity-association."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-45.md
---

# Amazon EKS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EKS examples using AWS CLI: update-pod-identity-association.

## update-pod-identity-association

<a name="eks_UpdatePodIdentityAssociation_cli_topic"></a>

The following code example shows how to use update-pod-identity-association.

AWS CLI
To update the EKS Pod Identity association
The following update-pod-identity-association example updates an EKS Pod Identity association by changing the associated IAM role from arn:aws:iam::123456789012:role/my-role to arn:aws:iam::123456789012:role/s3-role for association ID a-9njjin9gfghecgocd. This API only allows updating the associated IAM role.

```
aws eks update-pod-identity-association \
    --cluster-name {{eks-customer}} \
    --association-id {{a-9njjin9gfghecgocd}} \
    --role-arn {{arn:aws:iam::123456789012:role/s3-role}}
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
        "modifiedAt": "2025-05-25T21:01:53.120000-05:00"
    }
}
```
For more information, see [Learn how EKS Pod Identity grants pods access to AWS services](https://docs.aws.amazon.com/eks/latest/userguide/pod-identities.html) in the *Amazon EKS User Guide*.
+  For API details, see [UpdatePodIdentityAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/eks/update-pod-identity-association.html) in *AWS CLI Command Reference*.
