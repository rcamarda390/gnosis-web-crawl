---
title: "CodeArtifact examples using AWS CLI: put-domain-permissions-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codeartifact_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeArtifact examples using AWS CLI: put-domain-permissions-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeartifact-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeartifact-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeartifact-code-examples-12.md
---

# CodeArtifact examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codeartifact_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeArtifact examples using AWS CLI: put-domain-permissions-policy.

## put-domain-permissions-policy

<a name="codeartifact_PutDomainPermissionsPolicy_cli_topic"></a>

The following code example shows how to use put-domain-permissions-policy.

AWS CLI
To attach a permissions policy to a domain
The following put-domain-permissions-policy example attaches a permission policy that is defined in the policy.json file to a domain named test-domain.

```
aws codeartifact put-domain-permissions-policy \
    --domain {{test-domain}} \
    --policy-document {{file://PATH/TO/policy.json}}
```
Contents of policy.json:

```
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ContributorPolicy",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::123456789012:root"
            },
            "Action": [
                "codeartifact:CreateRepository",
                "codeartifact:DescribeDomain",
                "codeartifact:GetAuthorizationToken",
                "codeartifact:GetDomainPermissionsPolicy",
                "codeartifact:ListRepositoriesInDomain",
                "sts:GetServiceBearerToken"
            ],
            "Resource": "*"
        }
    ]
}
```
Output:

```
{
    "policy": {
        "resourceArn": "arn:aws:codeartifact:region-id:123456789012:domain/test-domain",
        "document": "{ ...policy document content...}",
        "revision": "MQlyyTQRASRU3HB58gBtSDHXG7Q3hvxxxxxxx="
    }
}
```
For more information, see [Set a domain policy](https://docs.aws.amazon.com/codeartifact/latest/ug/domain-policies.html#set-domain-policy) in the *AWS CodeArtifact User Guide*.
+  For API details, see [PutDomainPermissionsPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codeartifact/put-domain-permissions-policy.html) in *AWS CLI Command Reference*.

## put-repository-permissions-policy

<a name="codeartifact_PutRepositoryPermissionsPolicy_cli_topic"></a>

The following code example shows how to use put-repository-permissions-policy.

AWS CLI
To attach a permissions policy to a repository
The following put-repository-permissions-policy example attaches a permission policy that is defined in the policy.json file to a repository named test-repo.

```
aws codeartifact put-repository-permissions-policy \
    --domain {{test-domain}} \
    --repository {{test-repo}} \
    --policy-document {{file://PATH/TO/policy.json}}
```
Contents of policy.json:

```
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::123456789012:root"
            },
            "Action": [
                "codeartifact:DescribePackageVersion",
                "codeartifact:DescribeRepository",
                "codeartifact:GetPackageVersionReadme",
                "codeartifact:GetRepositoryEndpoint",
                "codeartifact:ListPackages",
                "codeartifact:ListPackageVersions",
                "codeartifact:ListPackageVersionAssets",
                "codeartifact:ListPackageVersionDependencies",
                "codeartifact:ReadFromRepository"
            ],
            "Resource": "*"
        }
    ]
}
```
Output:

```
{
    "policy": {
        "resourceArn": "arn:aws:codeartifact:region-id:123456789012:repository/test-domain/test-repo",
        "document": "{ ...policy document content...}",
        "revision": "MQlyyTQRASRU3HB58gBtSDHXG7Q3hvxxxxxxx="
    }
}
```
For more information, see [Set a policy](https://docs.aws.amazon.com/codeartifact/latest/ug/repo-policies.html#setting-a-policy) in the *AWS CodeArtifact User Guide*.
+  For API details, see [PutRepositoryPermissionsPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codeartifact/put-repository-permissions-policy.html) in *AWS CLI Command Reference*.
