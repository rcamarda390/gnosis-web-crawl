---
title: "Amazon EKS examples using AWS CLI: update-addon (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EKS examples using AWS CLI: update-addon (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-38.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-40.md
---

# Amazon EKS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EKS examples using AWS CLI: update-addon (cont. 2).

## update-addon (cont. 2)

```
{
    "update": {
        "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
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
            },
            {
                "type": "ResolveConflicts",
                "value": "PRESERVE"
            },
            {
                "type": "ConfigurationValues",
                "value": "{\"resources\": {\"limits\":{\"cpu\":\"100m\"}, \"requests\":{\"cpu\":\"50m\"}}}"
            }
        ],
        "createdAt": "2024-04-12T16:16:27.363000-04:00",
        "errors": []
    }
}
```
For more information, see [Managing Amazon EKS add-ons - Updating an add-on](https://docs.aws.amazon.com/eks/latest/userguide/updating-an-add-on.html) in the *Amazon EKS User Guide*.
Example 4: To update an Amazon EKS add-on with custom JSON configuration values file
The following update-addon example command updates an Amazon EKS add-on with custom JSON configuration values and resolve conflicts details.

```
aws eks update-addon \
    --cluster-name {{my-eks-cluster}} \
    --addon-name {{vpc-cni}} \
    --service-account-role-arn {{arn:aws:iam::123456789012:role/eksctl-my-eks-cluster-addon-vpc-cni-Role1-YfakrqOC1UTm}} \
    --addon-version {{v1.17.1-eksbuild.1}} \
    --configuration-values '{{file://configuration-values.json}}' \
    --resolve-conflicts {{PRESERVE}}
```
Contents of configuration-values.json:

```
{
    "resources": {
        "limits": {
            "cpu": "100m"
        },
        "requests": {
            "cpu": "50m"
        }
    },
    "env": {
        "AWS_VPC_K8S_CNI_LOGLEVEL": "ERROR"
    }
}
```
Output:

## update-addon (cont. 3)

```
{
    "update": {
        "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
        "status": "InProgress",
        "type": "AddonUpdate",
        "params": [
            {
                "type": "AddonVersion",
                "value": "v1.17.1-eksbuild.1"
            },
            {
                "type": "ServiceAccountRoleArn",
                "value": "arn:aws:iam::123456789012:role/eksctl-my-eks-cluster-addon-vpc-cni-Role1-YfakrqOC1UTm"
            },
            {
                "type": "ResolveConflicts",
                "value": "PRESERVE"
            },
            {
                "type": "ConfigurationValues",
                "value": "{\n    \"resources\": {\n        \"limits\": {\n            \"cpu\": \"100m\"\n        },\n        \"requests\": {\n            \"cpu\": \"50m\"\n        }\n    },\n    \"env\": {\n        \"AWS_VPC_K8S_CNI_LOGLEVEL\": \"ERROR\"\n    }\n}"
            }
        ],
        "createdAt": "2024-04-12T16:22:55.519000-04:00",
        "errors": []
    }
}
```
For more information, see [Managing Amazon EKS add-ons - Updating an add-on](https://docs.aws.amazon.com/eks/latest/userguide/updating-an-add-on.html) in the *Amazon EKS User Guide*.
Example 5: To update an Amazon EKS add-on with custom YAML configuration values file
The following update-addon example command updates an Amazon EKS add-on with custom YAML configuration values and resolve conflicts details.

```
aws eks update-addon \
    --cluster-name {{my-eks-cluster}} \
    --addon-name {{vpc-cni}} \
    --service-account-role-arn {{arn:aws:iam::123456789012:role/eksctl-my-eks-cluster-addon-vpc-cni-Role1-YfakrqOC1UTm}} \
    --addon-version {{v1.18.0-eksbuild.1}} \
    --configuration-values '{{file://configuration-values.yaml}}' \
    --resolve-conflicts {{PRESERVE}}
```
Contents of configuration-values.yaml:

```
resources:
    limits:
        cpu: '100m'
    requests:
        cpu: '50m'
env:
    AWS_VPC_K8S_CNI_LOGLEVEL: 'DEBUG'
```
Output:
