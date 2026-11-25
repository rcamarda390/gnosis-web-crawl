---
title: "Amazon Inspector examples using AWS CLI: describe-resource-groups"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_inspector2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Inspector examples using AWS CLI: describe-resource-groups."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples-7.md
---

# Amazon Inspector examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_inspector2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Inspector examples using AWS CLI: describe-resource-groups.

## describe-resource-groups

<a name="inspector_DescribeResourceGroups_cli_topic"></a>

The following code example shows how to use describe-resource-groups.

AWS CLI
To describe resource groups
The following describe-resource-groups example describes the resource group with the ARN of arn:aws:inspector:us-west-2:123456789012:resourcegroup/0-PyGXopAI.

```
aws inspector describe-resource-groups \
    --resource-group-arns {{arn:aws:inspector:us-west-2:123456789012:resourcegroup/0-PyGXopAI}}
```
Output:

```
{
    "failedItems": {},
    "resourceGroups": [
        {
            "arn": "arn:aws:inspector:us-west-2:123456789012:resourcegroup/0-PyGXopAI",
            "createdAt": 1458074191.098,
            "tags": [
                {
                    "key": "Name",
                    "value": "example"
                }
            ]
        }
    ]
}
```
+  For API details, see [DescribeResourceGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/describe-resource-groups.html) in *AWS CLI Command Reference*.

## describe-rules-packages

<a name="inspector_DescribeRulesPackages_cli_topic"></a>

The following code example shows how to use describe-rules-packages.

AWS CLI
To describe rules packages
The following describe-rules-packages example describes the rules package with the ARN of arn:aws:inspector:us-west-2:758058086616:rulespackage/0-9hgA516p.

```
aws inspector describe-rules-packages \
    --rules-package-arns {{arn:aws:inspector:us-west-2:758058086616:rulespackage/0-9hgA516p}}
```
Output:

```
{
    "failedItems": {},
    "rulesPackages": [
        {
            "arn": "arn:aws:inspector:us-west-2:758058086616:rulespackage/0-9hgA516p",
            "description": "The rules in this package help verify whether the EC2 instances in your application are exposed to Common Vulnerabilities and Exposures (CVEs). Attacks can exploit unpatched vulnerabilities to compromise the confidentiality, integrity, or availability of your service or data. The CVE system provides a reference for publicly known information security vulnerabilities and exposures. For more information, see [https://cve.mitre.org/](https://cve.mitre.org/). If a particular CVE appears in one of the produced Findings at the end of a completed Inspector assessment, you can search [https://cve.mitre.org/](https://cve.mitre.org/) using the CVE's ID (for example, \"CVE-2009-0021\") to find detailed information about this CVE, its severity, and how to mitigate it. ",
            "name": "Common Vulnerabilities and Exposures",
            "provider": "Amazon Web Services, Inc.",
            "version": "1.1"
        }
    ]
}
```
+  For API details, see [DescribeRulesPackages](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/describe-rules-packages.html) in *AWS CLI Command Reference*.

## disassociate-member

<a name="inspector2_DisassociateMember_cli_topic"></a>

The following code example shows how to use disassociate-member.

AWS CLI
To disassociate a member account from an Amazon Inspector delegated administrator
The following disassociate-member example disassociates an AWS account from an Amazon Inspector delegated administrator.

```
aws inspector2 disassociate-member \
    --account-id {{123456789012}}
```
Output:

```
{
    "accountId": "123456789012"
}
```
For more information, see [Managing multiple accounts in Amazon Inspector with AWS Organizations](https://docs.aws.amazon.com/inspector/latest/user/managing-multiple-accounts.html) in the *Amazon Inspector User Guide*.
+  For API details, see [DisassociateMember](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector2/disassociate-member.html) in *AWS CLI Command Reference*.
