---
title: "AWS CodeConnections examples using AWS CLI: list-connections"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codestar-connections_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS CodeConnections examples using AWS CLI: list-connections."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codestar-connections-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codestar-connections-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codestar-connections-code-examples-4.md
---

# AWS CodeConnections examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codestar-connections_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS CodeConnections examples using AWS CLI: list-connections.

## list-connections

<a name="codestar-connections_ListConnections_cli_topic"></a>

The following code example shows how to use list-connections.

AWS CLI
To list connections
The following list-connections example retrieves a list of all connections in your account for the Bitbucket provider type.

```
aws codestar-connections list-connections \
    --provider-type-filter {{Bitbucket}} \
    --max-results {{5}} \
    --{{next-token}} next-token
```
Output:

```
{
    "Connections": [
        {
            "ConnectionName": "my-connection",
            "ProviderType": "Bitbucket",
            "ConnectionStatus": "PENDING",
            "ConnectionArn": "arn:aws:codestar-connections:us-west-2:123456789012:connection/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "OwnerAccountId": "123456789012"
        },
        {
            "ConnectionName": "my-other-connection",
            "ProviderType": "Bitbucket",
            "ConnectionStatus": "AVAILABLE",
            "ConnectionArn": "arn:aws:codestar-connections:us-west-2:123456789012:connection/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "OwnerAccountId": "123456789012"
        }
    ],
    "NextToken": "next-token"
}
```
For more information, see [List connections (CLI)](https://docs.aws.amazon.com/dtconsole/latest/userguide/connections-list.html#connections-list-cli) in the *Developer Tools console User Guide*.
+  For API details, see [ListConnections](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codestar-connections/list-connections.html) in *AWS CLI Command Reference*.

## list-hosts

<a name="codestar-connections_ListHosts_cli_topic"></a>

The following code example shows how to use list-hosts.

AWS CLI
To list hosts
The following list-hosts example retrieves a list of all hosts in your account.

```
aws codestar-connections list-hosts
```
Output:

```
{
    "Hosts": [
        {
            "Name": "My-Host",
            "HostArn": "arn:aws:codestar-connections:us-west-2:123456789012:host/My-Host-28aef605",
            "ProviderType": "GitHubEnterpriseServer",
            "ProviderEndpoint": "https://my-instance.test.dev",
            "Status": "AVAILABLE"
        }
    ]
}
```
For more information, see [List hosts (CLI)](https://docs.aws.amazon.com/dtconsole/latest/userguide/connections-host-list.html) in the *Developer Tools console User Guide*.
+  For API details, see [ListHosts](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codestar-connections/list-hosts.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="codestar-connections_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list tags
The following list-tags-for-resource example retrieves a list of all tags attached to the specified connections resource.

```
aws codestar-connections list-tags-for-resource \
    --resource-arn {{arn:aws:codestar-connections:us-west-2:123456789012:connection/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "Tags": [
        {
            "Key": "Project",
            "Value": "ProjectA"
        },
        {
            "Key": "ReadOnly",
            "Value": "true"
        }
    ]
}
```
For more information, see [View tags for a connections resource](https://docs.aws.amazon.com/dtconsole/latest/userguide/connections-tag.html#connections-tag-view) in the *Developer Tools console User Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codestar-connections/list-tags-for-resource.html) in *AWS CLI Command Reference*.
