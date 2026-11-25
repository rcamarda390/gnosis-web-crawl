---
title: "Amazon EKS examples using AWS CLI: update-addon"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EKS examples using AWS CLI: update-addon."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-37.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-39.md
---

# Amazon EKS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EKS examples using AWS CLI: update-addon.

## update-addon

<a name="eks_UpdateAddon_cli_topic"></a>

The following code example shows how to use update-addon.

AWS CLI
Example 1: To update an Amazon EKS add-on with service account role ARN
The following update-addon example command updates an Amazon EKS add-on with service account role ARN.

```
aws eks update-addon \
    --cluster-name {{my-eks-cluster}} \
    --addon-name {{vpc-cni}} \
    --service-account-role-arn {{arn:aws:iam::123456789012:role/eksctl-my-eks-cluster-addon-vpc-cni-Role1-YfakrqOC1UTm}}
```
Output:

```
{
    "update": {
        "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "status": "InProgress",
        "type": "AddonUpdate",
        "params": [
            {
                "type": "ServiceAccountRoleArn",
                "value": "arn:aws:iam::123456789012:role/eksctl-my-eks-cluster-addon-vpc-cni-Role1-YfakrqOC1UTm"
            }
        ],
        "createdAt": "2024-04-12T16:04:55.614000-04:00",
        "errors": []
    }
}
```
For more information, see [Managing Amazon EKS add-ons - Updating an add-on](https://docs.aws.amazon.com/eks/latest/userguide/updating-an-add-on.html) in the *Amazon EKS User Guide*.
Example 2: To update an Amazon EKS add-on with specific add-on version
The following update-addon example command updates an Amazon EKS add-on with specific add-on version.

```
aws eks update-addon \
    --cluster-name {{my-eks-cluster}} \
    --addon-name {{vpc-cni}} \
    --service-account-role-arn {{arn:aws:iam::123456789012:role/eksctl-my-eks-cluster-addon-vpc-cni-Role1-YfakrqOC1UTm}} \
    --addon-version {{v1.16.4-eksbuild.2}}
```
Output:

## update-addon (cont. 1)

```
{
    "update": {
        "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "status": "InProgress",
        "type": "AddonUpdate",
        "params": [
            {
                "type": "AddonVersion",
                "value": "v1.16.4-eksbuild.2"
            },
            {
                "type": "ServiceAccountRoleArn",
                "value": "arn:aws:iam::123456789012:role/eksctl-my-eks-cluster-addon-vpc-cni-Role1-YfakrqOC1UTm"
            }
        ],
        "createdAt": "2024-04-12T16:07:16.550000-04:00",
        "errors": []
    }
}
```
For more information, see [Managing Amazon EKS add-ons - Updating an add-on](https://docs.aws.amazon.com/eks/latest/userguide/updating-an-add-on.html) in the *Amazon EKS User Guide*.
Example 3: To update an Amazon EKS add-on with custom configuration values and resolve conflicts details
The following update-addon example command updates an Amazon EKS add-on with custom configuration values and resolve conflicts details.

```
aws eks update-addon \
    --cluster-name {{my-eks-cluster}} \
    --addon-name {{vpc-cni}} \
    --service-account-role-arn {{arn:aws:iam::123456789012:role/eksctl-my-eks-cluster-addon-vpc-cni-Role1-YfakrqOC1UTm}} \
    --addon-version {{v1.16.4-eksbuild.2}} \
    --configuration-values '{{{"resources": {"limits":{"cpu":"100m"}, "requests":{"cpu":"50m"}}}}}' \
    --resolve-conflicts {{PRESERVE}}
```
Output:
