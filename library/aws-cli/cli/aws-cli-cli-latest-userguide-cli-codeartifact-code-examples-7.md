---
title: "CodeArtifact examples using AWS CLI: get-repository-endpoint"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codeartifact_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeArtifact examples using AWS CLI: get-repository-endpoint."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeartifact-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeartifact-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeartifact-code-examples-8.md
---

# CodeArtifact examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codeartifact_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeArtifact examples using AWS CLI: get-repository-endpoint.

## get-repository-endpoint

<a name="codeartifact_GetRepositoryEndpoint_cli_topic"></a>

The following code example shows how to use get-repository-endpoint.

AWS CLI
To get a repository's URL endpoint
The following get-repository-endpoint example returns the npm endpoint for the test-repo repository.

```
aws codeartifact get-repository-endpoint \
    --domain {{test-domain}} \
    --repository {{test-repo}} \
    --format {{npm}}
```
Output:

```
{
    "repositoryEndpoint": "https://test-domain-111122223333.d.codeartifact.us-west-2.amazonaws.com/npm/test-repo/"
}
```
For more information, see [Connect to a repository](https://docs.aws.amazon.com/codeartifact/latest/ug/connect-repo.html) in the *AWS CodeArtifact User Guide*.
+  For API details, see [GetRepositoryEndpoint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codeartifact/get-repository-endpoint.html) in *AWS CLI Command Reference*.

## get-repository-permissions-policy

<a name="codeartifact_GetRepositoryPermissionsPolicy_cli_topic"></a>

The following code example shows how to use get-repository-permissions-policy.

AWS CLI
To get the permissions policy document for a repository
The following get-repository-permissions-policy example gets the permission policy attached to a repository named test-repo.

```
aws codeartifact get-repository-permissions-policy \
    --domain {{test-domain}} \
    --repository {{test-repo}}
```
Output:

```
{
    "policy": {
        "resourceArn": "arn:aws:codeartifact:us-west-2:123456789012:repository/test-domain/test-repo",
        "document": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:root\"},\"Action\":[\"codeartifact:DescribePackageVersion\",\"codeartifact:DescribeRepository\",\"codeartifact:GetPackageVersionReadme\",\"codeartifact:GetRepositoryEndpoint\",\"codeartifact:ListPackages\",\"codeartifact:ListPackageVersions\",\"codeartifact:ListPackageVersionAssets\",\"codeartifact:ListPackageVersionDependencies\",\"codeartifact:ReadFromRepository\"],\"Resource\":\"*\"}]}"
    }
}
```
For more information, see [Read a policy](https://docs.aws.amazon.com/codeartifact/latest/ug/repo-policies.html#setting-a-policy) in the *AWS CodeArtifact User Guide*.
+  For API details, see [GetRepositoryPermissionsPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codeartifact/get-repository-permissions-policy.html) in *AWS CLI Command Reference*.

## list-domains

<a name="codeartifact_ListDomains_cli_topic"></a>

The following code example shows how to use list-domains.

AWS CLI
To list domains
The following list-domains example returns a summary of all domains owned by the AWS account that makes the call.

```
aws codeartifact list-domains
```
Output:

```
{
    "domains": [
        {
            "name": "my-domain",
            "owner": "123456789012",
            "status": "Active",
            "encryptionKey": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
        },
        {
            "name": "test-domain",
            "owner": "123456789012",
            "status": "Active",
            "encryptionKey": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
        }
    ]
}
```
For more information, see [Working with domains in CodeArtifact](https://docs.aws.amazon.com/codeartifact/latest/ug/domains.html) in the *AWS CodeArtifact User Guide*.
+  For API details, see [ListDomains](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codeartifact/list-domains.html) in *AWS CLI Command Reference*.
