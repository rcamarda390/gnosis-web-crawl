---
title: "CodeArtifact examples using AWS CLI: disassociate-external-connection"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codeartifact_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeArtifact examples using AWS CLI: disassociate-external-connection."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeartifact-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeartifact-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeartifact-code-examples-6.md
---

# CodeArtifact examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codeartifact_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeArtifact examples using AWS CLI: disassociate-external-connection.

## disassociate-external-connection

<a name="codeartifact_DisassociateExternalConnection_cli_topic"></a>

The following code example shows how to use disassociate-external-connection.

AWS CLI
To remove an external connection from a repository
The following disassociate-external-connection example removes an external connection to npmjs.com from a repository named test-repo.

```
aws codeartifact disassociate-external-connection \
    --repository {{test-repo}} \
    --domain {{test-domain}} \
    --external-connection {{public:npmjs}}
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
        "upstreams": [],
        "externalConnections": []
    }
}
```
For more information, see [Remove an external connection](https://docs.aws.amazon.com/codeartifact/latest/ug/external-connection.html#removing-an-external-connection) in the *AWS CodeArtifact User Guide*.
+  For API details, see [DisassociateExternalConnection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codeartifact/disassociate-external-connection.html) in *AWS CLI Command Reference*.

## dispose-package-versions

<a name="codeartifact_DisposePackageVersions_cli_topic"></a>

The following code example shows how to use dispose-package-versions.

AWS CLI
To delete a package version's assets and set its status to Disposed
The following dispose-package-versions example deletes the assets of test-package version 4.0.0 and sets its status to Disposed.

```
aws codeartifact dispose-package-versions \
    --domain {{test-domain}} \
    --repository {{test-repo}} \
    --format {{npm}} \
    --package {{test-package}} \
    --versions {{4.0.0}}
```
Output:

```
{
    "successfulVersions": {
        "4.0.0": {
            "revision": "Ciqe5/9yicvkJT13b5/LdLpCyE6fqA7poa9qp+FilPs=",
            "status": "Disposed"
        }
    },
    "failedVersions": {}
}
```
For more information, see [Working with packages in CodeArtifact](https://docs.aws.amazon.com/codeartifact/latest/ug/packages.html) in the *AWS CodeArtifact User Guide*.
+  For API details, see [DisposePackageVersions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codeartifact/dispose-package-versions.html) in *AWS CLI Command Reference*.

## get-authorization-token

<a name="codeartifact_GetAuthorizationToken_cli_topic"></a>

The following code example shows how to use get-authorization-token.

AWS CLI
To get an authorization token
The following get-authorization-token example retrieves a CodeArtifact authorization token.

```
aws codeartifact get-authorization-token \
    --domain {{test-domain}} \
    --query {{authorizationToken}} \
    --output {{text}}
```
Output:

```
This command will return the authorization token. You can store the output in an environment variable when calling the command.
```
For more information, see [Configure and use pip with CodeArtifact](https://docs.aws.amazon.com/codeartifact/latest/ug/python-configure-pip.html) in the *AWS CodeArtifact User Guide*.
+  For API details, see [GetAuthorizationToken](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codeartifact/get-authorization-token.html) in *AWS CLI Command Reference*.
