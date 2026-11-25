---
title: "AWS CodeConnections examples using AWS CLI: delete-host"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codestar-connections_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS CodeConnections examples using AWS CLI: delete-host."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codestar-connections-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codestar-connections-code-examples-3.md
---

# AWS CodeConnections examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codestar-connections_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS CodeConnections examples using AWS CLI: delete-host.

## delete-host

<a name="codestar-connections_DeleteHost_cli_topic"></a>

The following code example shows how to use delete-host.

AWS CLI
To delete a host
The following delete-host example shows how to delete a host. Before you can delete a host, you must delete all connections associated with the host.

```
aws codestar-connections delete-host \
    --host-arn {{"arn:aws:codestar-connections:us-west-2 :123456789012:host/My-Host-28aef605"}}
```
This command produces no output.
For more information, see [Delete a host (CLI)](https://docs.aws.amazon.com/dtconsole/latest/userguide/connections-host-delete.html#connections-host-delete-cli) in the *Developer Tools console User Guide*.
+  For API details, see [DeleteHost](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codestar-connections/delete-host.html) in *AWS CLI Command Reference*.

## get-connection

<a name="codestar-connections_GetConnection_cli_topic"></a>

The following code example shows how to use get-connection.

AWS CLI
To get information about a connection
The following get-connection example shows details about a connection.

```
aws codestar-connections get-connection \
    --connection-arn {{arn:aws:codestar-connections:us-west-2:123456789012:connection/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "Connection": {
        "ConnectionName": "MyConnection",
        "ConnectionArn": "arn:aws:codestar-connections:us-west-2:123456789012:connection/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "ProviderType": "Bitbucket",
        "OwnerAccountId": "123456789012",
        "ConnectionStatus": "AVAILABLE"
    }
}
```
For more information, see [View connection details](https://docs.aws.amazon.com/dtconsole/latest/userguide/connections-view-details.html) in the *Developer Tools console User Guide*.
+  For API details, see [GetConnection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codestar-connections/get-connection.html) in *AWS CLI Command Reference*.

## get-host

<a name="codestar-connections_GetHost_cli_topic"></a>

The following code example shows how to use get-host.

AWS CLI
To get information about a host
The following get-host example shows details about a host.

```
aws codestar-connections get-host \
    --host-arn {{arn:aws:codestar-connections:us-west-2:123456789012:host/MyHost-28aef605}}
```
Output:

```
{
    "Name": "MyHost",
    "Status": "AVAILABLE",
    "ProviderType": "GitHubEnterpriseServer",
    "ProviderEndpoint": "https://test-instance-1.dev/"
}
```
For more information, see [View host details (CLI)](https://docs.aws.amazon.com/dtconsole/latest/userguide/connections-host-view.html) in the *Developer Tools console User Guide*.
+  For API details, see [GetHost](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codestar-connections/get-host.html) in *AWS CLI Command Reference*.
