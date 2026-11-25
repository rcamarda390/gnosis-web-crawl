---
title: "AWS DMS examples using AWS CLI: delete-connection"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_database-migration-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS DMS examples using AWS CLI: delete-connection."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples-9.md
---

# AWS DMS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_database-migration-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS DMS examples using AWS CLI: delete-connection.

## delete-connection

<a name="database-migration-service_DeleteConnection_cli_topic"></a>

The following code example shows how to use delete-connection.

AWS CLI
To delete a connection
The following delete-connection example disassociates an endpoint from a replication instance.

```
aws dms delete-connection \
    --endpoint-arn {{arn:aws:dms:us-west-2:123456789012:endpoint:6GGI6YPWWGAYUVLKIB732KEVWA}} \
    --replication-instance-arn {{arn:aws:dms:us-west-2:123456789012:rep:T3OM7OUB5NM2LCVZF7JPGJRNUE}}
```
Output:

```
{
    "Connection": {
        "ReplicationInstanceArn": "arn:aws:dms:us-west-2:123456789012:rep:T3OM7OUB5NM2LCVZF7JPGJRNUE",
        "EndpointArn": "arn:aws:dms:us-west-2:123456789012:endpoint:6GGI6YPWWGAYUVLKIB732KEVWA",
        "Status": "deleting",
        "EndpointIdentifier": "src-database-1",
        "ReplicationInstanceIdentifier": "my-repl-instance"
    }
}
```
For more information, see [https://docs.aws.amazon.com/dms/latest/userguide/CHAP\_Endpoints.Creating.html](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Endpoints.Creating.html) in the *AWS Database Migration Service User Guide*.
+  For API details, see [DeleteConnection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dms/delete-connection.html) in *AWS CLI Command Reference*.

## delete-data-provider

<a name="database-migration-service_DeleteDataProvider_cli_topic"></a>

The following code example shows how to use delete-data-provider.

AWS CLI
To delete a data provider
The following delete-data-provider example deletes a data provider identified by its ARN.

```
aws dms delete-data-provider \
    --data-provider-identifier {{arn:aws:dms:us-west-2:123456789012:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS}}
```
Output:

```
{
    "DataProvider": {
        "DataProviderName": "example-data-provider",
        "DataProviderArn": "arn:aws:dms:us-west-2:123456789012:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS",
        "DataProviderCreationTime": "2026-01-09T12:30:00.000000+00:00",
        "Description": "Example data provider for documentation",
        "Engine": "sqlserver",
        "Settings": {
            "MicrosoftSqlServerSettings": {
                "ServerName": "example-source-server.us-west-2.rds.amazonaws.com",
                "Port": 1433,
                "DatabaseName": "ExampleDatabase",
                "SslMode": "verify-full",
                "CertificateArn": "arn:aws:dms:us-west-2:123456789012:cert:EXAMPLEABCDEFGHIJKLMNOPQRS"
            }
        }
    }
}
```
For more information, see [Working with data providers](https://docs.aws.amazon.com/dms/latest/userguide/data-providers.html) in the *AWS Database Migration Service User Guide*.
+  For API details, see [DeleteDataProvider](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dms/delete-data-provider.html) in *AWS CLI Command Reference*.
