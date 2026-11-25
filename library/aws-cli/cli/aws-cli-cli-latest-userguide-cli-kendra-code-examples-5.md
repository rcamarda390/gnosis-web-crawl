---
title: "Amazon Kendra examples using AWS CLI: update-data-source"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kendra_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Kendra examples using AWS CLI: update-data-source."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kendra-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kendra-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kendra-code-examples-6.md
---

# Amazon Kendra examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kendra_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Kendra examples using AWS CLI: update-data-source.

## update-data-source

<a name="kendra_UpdateDataSource_cli_topic"></a>

The following code example shows how to use update-data-source.

AWS CLI
To update an Amazon Kendra data source connector
The following update-data-source example updates the configuration of an Amazon Kendra data source connector. If the action is successful, the service either sends back no output, the HTTP status code 200, or the AWS CLI return code 0. You can use describe-data-source to view the configuration and status of a data source connector.

```
aws kendra update-data-source \
    --id {{exampledatasource1}} \
    --index-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --name {{"new name for example data source 1"}} \
    --description {{"new description for example data source 1"}} \
    --role-arn {{arn:aws:iam::my-account-id:role/KendraNewRoleForExampleDataSource}} \
    --configuration {{file://s3schemanewconfig.json}} \
    --custom-document-enrichment-configuration '{{{"PostExtractionHookConfiguration": {"LambdaArn": "arn:aws:iam::my-account-id:function/my-function-ocr-docs", "S3Bucket": "s3://amzn-s3-demo-bucket/scanned-image-text-example-docs"}, "RoleArn": "arn:aws:iam:my-account-id:role/KendraNewRoleForCDE"}}}' \
    --language-code {{"es"}} \
    --schedule {{"0 0 18 ? * MON,WED,FRI *"}} \
    --vpc-configuration '{{{"SecurityGroupIds": ["sg-1234567890abcdef0"], "SubnetIds": ["subnet-1c234","subnet-2b134"]}}}'
```
Contents of s3schemanewconfig.json:

## update-data-source (cont. 1)

```
{
    "TemplateConfiguration": {
        "Template": {
            "connectionConfiguration": {
                "repositoryEndpointMetadata": {
                    "BucketName": "amzn-s3-demo-bucket"
                }
            },
            "repositoryConfigurations": {
                "document": {
                    "fieldMappings": [
                        {
                            "indexFieldName": "_document_title",
                            "indexFieldType": "STRING",
                            "dataSourceFieldName": "title"
                        }
                    ]
                }
            },
            "additionalProperties": {
                "inclusionPatterns": [
                    "*.txt",
                    "*.doc",
                    "*.docx"
                ],
                "inclusionPrefixes": [
                    "NewPublicExampleDocsFolder"
                ]
            },
            "syncMode": "FULL_CRAWL",
            "type": "S3",
            "version": "1.0.0"
        }
    }
}
```
This command produces no output.
For more information, see [Getting started with an Amazon Kendra index and data source connector](https://docs.aws.amazon.com/kendra/latest/dg/getting-started.html) in the *Amazon Kendra Developer Guide*.
+  For API details, see [UpdateDataSource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kendra/update-data-source.html) in *AWS CLI Command Reference*.
