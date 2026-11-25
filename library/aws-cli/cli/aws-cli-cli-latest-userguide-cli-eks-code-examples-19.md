---
title: "Amazon EKS examples using AWS CLI: describe-addon-configuration (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EKS examples using AWS CLI: describe-addon-configuration (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-18.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-20.md
---

# Amazon EKS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EKS examples using AWS CLI: describe-addon-configuration (cont. 2).

## describe-addon-configuration (cont. 2)

For more information, see [Determine fields you can customize for Amazon EKS add-ons](https://docs.aws.amazon.com/eks/latest/userguide/kubernetes-field-management.html) in the *Amazon EKS User Guide*.
Example 2: To describe the configuration options available when creating or updating Amazon coredns AddOns
The following describe-addon-configuration example returns all the available configuration schema you use when an add-on is created or updated for coredns add-on with respective version.

```
aws eks describe-addon-configuration \
    --addon-name {{coredns}} \
    --addon-version {{v1.8.7-eksbuild.4}}
```
Output:

## describe-addon-configuration (cont. 3)

```
{
    "addonName": "coredns",
    "addonVersion": "v1.8.7-eksbuild.4",
    "configurationSchema": "{\"$ref\":\"#/definitions/Coredns\",\"$schema\":\"http://json-schema.org/draft-06/schema#\",\"definitions\":{\"Coredns\":{\"additionalProperties\":false,\"properties\":{\"computeType\":{\"type\":\"string\"},\"corefile\":{\"description\":\"Entire corefile contents to use with installation\",\"type\":\"string\"},\"nodeSelector\":{\"additionalProperties\":{\"type\":\"string\"},\"type\":\"object\"},\"replicaCount\":{\"type\":\"integer\"},\"resources\":{\"$ref\":\"#/definitions/Resources\"}},\"title\":\"Coredns\",\"type\":\"object\"},\"Limits\":{\"additionalProperties\":false,\"properties\":{\"cpu\":{\"type\":\"string\"},\"memory\":{\"type\":\"string\"}},\"title\":\"Limits\",\"type\":\"object\"},\"Resources\":{\"additionalProperties\":false,\"properties\":{\"limits\":{\"$ref\":\"#/definitions/Limits\"},\"requests\":{\"$ref\":\"#/definitions/Limits\"}},\"title\":\"Resources\",\"type\":\"object\"}}}"
}
```
For more information, see [Determine fields you can customize for Amazon EKS add-ons](https://docs.aws.amazon.com/eks/latest/userguide/kubernetes-field-management.html) in the *Amazon EKS User Guide*.
+  For API details, see [DescribeAddonConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/eks/describe-addon-configuration.html) in *AWS CLI Command Reference*.

## describe-addon-versions

<a name="eks_DescribeAddonVersions_cli_topic"></a>

The following code example shows how to use describe-addon-versions.

AWS CLI
Example 1: To list all the available addons for EKS Cluster
The following describe-addon-versions example list all the available AWS addons.

```
aws eks describe-addon-versions  \
    --query '{{sort_by(addons  &owner)[].{publisher: publisher, owner: owner, addonName: addonName, type: type}}}' \
    --output {{table}}
```
Output:
