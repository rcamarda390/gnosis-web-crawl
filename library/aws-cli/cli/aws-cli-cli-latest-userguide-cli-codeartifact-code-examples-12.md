---
title: "CodeArtifact examples using AWS CLI: update-package-versions-status"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codeartifact_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeArtifact examples using AWS CLI: update-package-versions-status."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeartifact-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeartifact-code-examples-11.md
---

# CodeArtifact examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codeartifact_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeArtifact examples using AWS CLI: update-package-versions-status.

## update-package-versions-status

<a name="codeartifact_UpdatePackageVersionsStatus_cli_topic"></a>

The following code example shows how to use update-package-versions-status.

AWS CLI
To update package version status
The following update-package-versions-status example updates the status of version 4.0.0 of the test-package package to Archived.

```
aws codeartifact update-package-versions-status \
    --domain {{test-domain}} \
    --repository {{test-repo}} \
    --format {{npm}} \
    --package {{test-package}} \
    --versions {{4.0.0}} \
    --target-status {{Archived}}
```
Output:

```
{
    "successfulVersions": {
        "4.0.0": {
            "revision": "Ciqe5/9yicvkJT13b5/LdLpCyE6fqA7poa9qp+FilPs=",
            "status": "Archived"
        }
    },
    "failedVersions": {}
}
```
For more information, see [Update package version status](https://docs.aws.amazon.com/codeartifact/latest/ug/update-package-version-status.html) in the *AWS CodeArtifact User Guide*.
+  For API details, see [UpdatePackageVersionsStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codeartifact/update-package-versions-status.html) in *AWS CLI Command Reference*.

## update-repository

<a name="codeartifact_UpdateRepository_cli_topic"></a>

The following code example shows how to use update-repository.

AWS CLI
To update a repository
The following update-repository example updates the description of a repo named test-repo in a domain named test-domain to "this is an updated description".

```
aws codeartifact update-repository \
    --domain {{test-domain}} \
    --repository {{test-repo}} \
    --description {{"this is an updated description"}}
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
        "description": "this is an updated description",
        "upstreams": [],
        "externalConnections": []
    }
}
```
For more information, see [View or modify a repository configuration](https://docs.aws.amazon.com/codeartifact/latest/ug/config-repos.html) in the *AWS CodeArtifact User Guide*.
+  For API details, see [UpdateRepository](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codeartifact/update-repository.html) in *AWS CLI Command Reference*.
