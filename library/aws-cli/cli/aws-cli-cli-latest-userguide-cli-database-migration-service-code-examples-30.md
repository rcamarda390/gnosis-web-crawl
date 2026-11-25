---
title: "AWS DMS examples using AWS CLI: list-tags-for-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_database-migration-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS DMS examples using AWS CLI: list-tags-for-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples-29.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples-31.md
---

# AWS DMS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_database-migration-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS DMS examples using AWS CLI: list-tags-for-resource.

## list-tags-for-resource

<a name="database-migration-service_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list the tags for a resource
The following list-tags-for-resource example lists the tags for a replication instance.

```
aws dms list-tags-for-resource \
    --resource-arn {{arn:aws:dms:us-west-2:123456789012:rep:T3OM7OUB5NM2LCVZF7JPGJRNUE}}
```
Output:

```
{
    "TagList": [
        {
            "Key": "Project",
            "Value": "dbMigration"
        },
        {
            "Key": "Environment",
            "Value": "PROD"
        }
    ]
}
```
For more information, see [Tagging Resources](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Tagging.html) in the *AWS Database Migration Service User Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dms/list-tags-for-resource.html) in *AWS CLI Command Reference*.

## modify-conversion-configuration

<a name="database-migration-service_ModifyConversionConfiguration_cli_topic"></a>

The following code example shows how to use modify-conversion-configuration.

AWS CLI
To modify a conversion configuration
The following modify-conversion-configuration example enables generative AI assisted conversion and updates a conversion path setting for a migration project.

```
aws dms modify-conversion-configuration \
    --migration-project-identifier {{arn:aws:dms:us-west-2:123456789012:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS}} \
    --conversion-configuration '{{{"Common project settings":{"EnableGenAiConversion":true},"MSSQL_TO_AURORA_POSTGRESQL":{"ConvertProceduresToFunction":false}}}}'
```
Output:

```
{
    "MigrationProjectIdentifier": "arn:aws:dms:us-west-2:123456789012:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS"
}
```
For more information, see [Specifying schema conversion settings](https://docs.aws.amazon.com/dms/latest/userguide/schema-conversion-settings.html) in the *AWS Database Migration Service User Guide*.
+  For API details, see [ModifyConversionConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dms/modify-conversion-configuration.html) in *AWS CLI Command Reference*.

## modify-data-provider

<a name="database-migration-service_ModifyDataProvider_cli_topic"></a>

The following code example shows how to use modify-data-provider.

AWS CLI
To modify a data provider
The following modify-data-provider example updates the description and server name of a data provider.

```
aws dms modify-data-provider \
    --data-provider-identifier {{arn:aws:dms:us-west-2:123456789012:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS}} \
    --description {{"Updated data provider description"}} \
    --engine {{sqlserver}} \
    --settings {{MicrosoftSqlServerSettings={ServerName=new-source-server.us-west-2.rds.amazonaws.com}}}
```
Output:

```
{
    "DataProvider": {
        "DataProviderName": "example-data-provider",
        "DataProviderArn": "arn:aws:dms:us-west-2:123456789012:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS",
        "DataProviderCreationTime": "2026-01-09T12:30:00.000000+00:00",
        "Description": "Updated data provider description",
        "Engine": "sqlserver",
        "Settings": {
            "MicrosoftSqlServerSettings": {
                "ServerName": "new-source-server.us-west-2.rds.amazonaws.com",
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
+  For API details, see [ModifyDataProvider](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dms/modify-data-provider.html) in *AWS CLI Command Reference*.
