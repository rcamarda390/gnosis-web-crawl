---
title: "CodeArtifact examples using AWS CLI: create-domain"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codeartifact_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeArtifact examples using AWS CLI: create-domain."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeartifact-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeartifact-code-examples-3.md
---

# CodeArtifact examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codeartifact_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeArtifact examples using AWS CLI: create-domain.

## create-domain

<a name="codeartifact_CreateDomain_cli_topic"></a>

The following code example shows how to use create-domain.

AWS CLI
To create a domain
The following create-domain example creates a domain named test-domain.

```
aws codeartifact create-domain \
    --domain {{test-domain}}
```
Output:

```
{
    "domain": {
        "name": "test-domain",
        "owner": "123456789012",
        "arn": "arn:aws:codeartifact:us-west-2:123456789012:domain/test-domain",
        "status": "Active",
        "createdTime": "2020-10-20T13:16:48.559000-04:00",
        "encryptionKey": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "repositoryCount": 0,
        "assetSizeBytes": 0
    }
}
```
For more information, see [Create a domain](https://docs.aws.amazon.com/codeartifact/latest/ug/domain-create.html) in the *AWS CodeArtifact User Guide*.
+  For API details, see [CreateDomain](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codeartifact/create-domain.html) in *AWS CLI Command Reference*.

## create-repository

<a name="codeartifact_CreateRepository_cli_topic"></a>

The following code example shows how to use create-repository.

AWS CLI
To create a repository
The following create-repository example creates a repository named test-repo inside a domain named test-domain.

```
aws codeartifact create-repository \
    --domain {{test-domain}} \
    --domain-owner {{123456789012}} \
    --repository {{test-repo}} \
    --description {{"This is a test repository."}}
```
Output:

```
{
    "repository": {
        "name": "test-repo",
        "administratorAccount": "123456789012",
        "domainName": "test-domain",
        "domainOwner": "123456789012",
        "arn": "arn:aws:codeartifact:us-west-2:123456789012:repository/test-domain/test-repo",
        "description": "This is a test repository.",
        "upstreams": [],
        "externalConnections": []
    }
}
```
For more information, see [Create a domain](https://docs.aws.amazon.com/codeartifact/latest/ug/create-repo.html) in the *AWS CodeArtifact User Guide*.
+  For API details, see [CreateRepository](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codeartifact/create-repository.html) in *AWS CLI Command Reference*.

## delete-domain-permissions-policy

<a name="codeartifact_DeleteDomainPermissionsPolicy_cli_topic"></a>

The following code example shows how to use delete-domain-permissions-policy.

AWS CLI
To delete the permissions policy document from a domain
The following delete-domain-permissions-policy example deletes the permission policy from a domain named test-domain.

```
aws codeartifact delete-domain-permissions-policy \
    --domain {{test-domain}}
```
Output:

```
{
    "policy": {
        "resourceArn": "arn:aws:codeartifact:us-west-2:123456789012:domain/test-domain",
        "document": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Sid\":\"BasicDomainPolicy\",\"Action\":[\"codeartifact:GetDomainPermissionsPolicy\",\"codeartifact:ListRepositoriesInDomain\",\"codeartifact:GetAuthorizationToken\",\"codeartifact:CreateRepository\"],\"Effect\":\"Allow\",\"Resource\":\"*\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:root\"}}]}"
    }
}
```
For more information, see [Delete a domain policy](https://docs.aws.amazon.com/codeartifact/latest/ug/domain-policies.html#deleting-a-domain-policy) in the *AWS CodeArtifact User Guide*.
+  For API details, see [DeleteDomainPermissionsPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codeartifact/delete-domain-permissions-policy.html) in *AWS CLI Command Reference*.
