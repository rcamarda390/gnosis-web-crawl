---
title: "CodeArtifact examples using AWS CLI: get-domain-permissions-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codeartifact_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeArtifact examples using AWS CLI: get-domain-permissions-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeartifact-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeartifact-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeartifact-code-examples-7.md
---

# CodeArtifact examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codeartifact_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeArtifact examples using AWS CLI: get-domain-permissions-policy.

## get-domain-permissions-policy

<a name="codeartifact_GetDomainPermissionsPolicy_cli_topic"></a>

The following code example shows how to use get-domain-permissions-policy.

AWS CLI
To get the permissions policy document for a domain
The following get-domain-permissions-policy example gets the permission policy attached to a domain named test-domain.

```
aws codeartifact get-domain-permissions-policy \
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
For more information, see [Read a domain policy](https://docs.aws.amazon.com/codeartifact/latest/ug/domain-policies.html#reading-a-domain-policy) in the *AWS CodeArtifact User Guide*.
+  For API details, see [GetDomainPermissionsPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codeartifact/get-domain-permissions-policy.html) in *AWS CLI Command Reference*.

## get-package-version-asset

<a name="codeartifact_GetPackageVersionAsset_cli_topic"></a>

The following code example shows how to use get-package-version-asset.

AWS CLI
To get an asset from a package version
The following get-package-version-asset example retrieves the package.tgz asset for version 4.0.0 of an npm package named test-package.

```
aws codeartifact get-package-version-asset {{outfileName}} \
    --domain {{test-domain}} \
    --repository {{test-repo}} \
    --format {{npm}} \
    --package {{test-package}} \
    --package-version {{4.0.0}} \
    --asset '{{package.tgz}}'
```
The command also stores the raw asset in the file provided in place of outfileName.
Output:

```
{
    "assetName": "package.tgz",
    "packageVersion": "4.0.0",
    "packageVersionRevision": "Ciqe5/9yicvkJT13b5/LdLpCyE6fqA7poa9qp+FilPs="
}
```
For more information, see [List package version assets](https://docs.aws.amazon.com/codeartifact/latest/ug/list-assets.html) in the *AWS CodeArtifact User Guide*.
+  For API details, see [GetPackageVersionAsset](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codeartifact/get-package-version-asset.html) in *AWS CLI Command Reference*.

## get-package-version-readme

<a name="codeartifact_GetPackageVersionReadme_cli_topic"></a>

The following code example shows how to use get-package-version-readme.

AWS CLI
To get a package version's readme file
The following get-package-version-readme example retrieves the readme file for version 4.0.0 of an npm package named test-package.

```
aws codeartifact get-package-version-readme \
    --domain {{test-domain}} \
    --repository {{test-repo}} \
    --format {{npm}} \
    --package {{test-package}} \
    --package-version {{4.0.0}}
```
Output:

```
{
    "format": "npm",
    "package": "test-package",
    "version": "4.0.0",
    "readme": "<div align=\"center\">\n   <a href=\"https://github.com/test-package/testpack\">\n   </a>\n</div>\n",
    "versionRevision": "Ciqe5/9yicvkJT13b5/LdLpCyE6fqA7poa9qp+FilPs="
}
```
For more information, see [View package version readme file](https://docs.aws.amazon.com/codeartifact/latest/ug/describe-package-version.html#view-package-readme) in the *AWS CodeArtifact User Guide*.
+  For API details, see [GetPackageVersionReadme](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codeartifact/get-package-version-readme.html) in *AWS CLI Command Reference*.
