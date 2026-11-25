---
title: "Amazon EKS examples using AWS CLI: associate-identity-provider-config"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EKS examples using AWS CLI: associate-identity-provider-config."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-3.md
---

# Amazon EKS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EKS examples using AWS CLI: associate-identity-provider-config.

## associate-identity-provider-config

<a name="eks_AssociateIdentityProviderConfig_cli_topic"></a>

The following code example shows how to use associate-identity-provider-config.

AWS CLI
To associate an identity provider with your Amazon EKS cluster
The following associate-identity-provider-config example associates an identity provider to your Amazon EKS Cluster.

```
aws eks associate-identity-provider-config \
    --cluster-name {{my-eks-cluster}} \
    --oidc '{{identityProviderConfigName=my-identity-provider,issuerUrl=https://oidc.eks.us-west-2.amazonaws.com/id/38D6A4619A0A69E342B113ED7F1A7652,clientId=kubernetes,usernameClaim=email,usernamePrefix=my-username-prefix,groupsClaim=my-claim,groupsPrefix=my-groups-prefix,requiredClaims={Claim1=value1,Claim2=value2}}}' \
    --tags {{env=dev}}
```
Output:

```
{
    "update": {
        "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "status": "InProgress",
        "type": "AssociateIdentityProviderConfig",
        "params": [
            {
                "type": "IdentityProviderConfig",
                "value": "[{\"type\":\"oidc\",\"name\":\"my-identity-provider\"}]"
            }
        ],
        "createdAt": "2024-04-11T13:46:49.648000-04:00",
        "errors": []
    },
    "tags": {
        "env": "dev"
    }
}
```
For more information, see [Authenticate users for your cluster from an OpenID Connect identity provider - Associate an OIDC identity provider](https://docs.aws.amazon.com/eks/latest/userguide/authenticate-oidc-identity-provider.html#associate-oidc-identity-provider) in the *Amazon EKS User Guide*.
+  For API details, see [AssociateIdentityProviderConfig](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/eks/associate-identity-provider-config.html) in *AWS CLI Command Reference*.

## create-access-entry

<a name="eks_CreateAccessEntry_cli_topic"></a>

The following code example shows how to use create-access-entry.

AWS CLI
Example 1: To create the access entry for EKS cluster
The following create-access-entry example creates an access entry that allows an IAM principal to access the EKS cluster.

```
aws eks create-access-entry \
    --cluster-name {{eks-customer}} \
    --principal-arn {{arn:aws:iam::123456789012:user/eks-user}}
```
Output:

```
{
    "accessEntry": {
        "clusterName": "eks-customer",
        "principalArn": "arn:aws:iam::123456789012:user/eks-user",
        "kubernetesGroups": [],
        "accessEntryArn": "arn:aws:eks:us-west-2:123456789012:access-entry/eks-customer/user/123456789012/eks-user/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "createdAt": "2025-04-14T22:45:48.097000-05:00",
        "modifiedAt": "2025-04-14T22:45:48.097000-05:00",
        "tags": {},
        "username": "arn:aws:iam::123456789012:user/eks-user",
        "type": "STANDARD"
    }
}
```
For more information, see [Create access entries](https://docs.aws.amazon.com/eks/latest/userguide/creating-access-entries.html) in the *Amazon EKS User Guide*.
Example 2: To create the access entry for EKS cluster by specifying the type of access entry
The following create-access-entry example creates an access entry of type EC2_LINUX in the EKS cluster. By default, a type STANDARD access entry is created. Apart from the default, if we specify any other access entry types, an IAM role ARN needs to be passed in the CLI.

```
aws eks create-access-entry \
    --cluster-name {{eks-customer}} \
    --principal-arn {{arn:aws:iam::123456789012:role/admin-test-ip}} \
    --type {{EC2_LINUX}}
```
Output:
