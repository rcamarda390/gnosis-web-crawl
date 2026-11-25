---
title: "AWS DMS examples using AWS CLI: describe-metadata-model-assessments (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_database-migration-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS DMS examples using AWS CLI: describe-metadata-model-assessments (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples-19.md
---

# AWS DMS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_database-migration-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS DMS examples using AWS CLI: describe-metadata-model-assessments (cont. 1).

## describe-metadata-model-assessments (cont. 1)

```
{
    "Requests": [
        {
            "Status": "SUCCESS",
            "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "MigrationProjectArn": "arn:aws:dms:us-west-2:123456789012:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS"
        },
        {
            "Status": "IN_PROGRESS",
            "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "MigrationProjectArn": "arn:aws:dms:us-west-2:123456789012:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
            "Progress": {
                "ProgressPercent": 50.0,
                "TotalObjects": 100,
                "ProgressStep": "ANALYZING",
                "ProcessedObject": {
                    "Name": "ExampleTable",
                    "Type": "table",
                    "EndpointType": "SOURCE"
                }
            }
        },
        {
            "Status": "FAILED",
            "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "MigrationProjectArn": "arn:aws:dms:us-west-2:123456789012:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
            "Error": {
                "defaultErrorDetails": {
                    "Message": "No objects were found according to the specified selection rules. Please review your selection rules and try again."
                }
            }
        }
    ]
}
```
For more information, see [Creating database migration assessment reports](https://docs.aws.amazon.com/dms/latest/userguide/assessment-reports.html) in the *AWS Database Migration Service User Guide*.
+  For API details, see [DescribeMetadataModelAssessments](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dms/describe-metadata-model-assessments.html) in *AWS CLI Command Reference*.

## describe-metadata-model-children

<a name="database-migration-service_DescribeMetadataModelChildren_cli_topic"></a>

The following code example shows how to use describe-metadata-model-children.

AWS CLI
To describe metadata model children
The following describe-metadata-model-children example retrieves the child metadata models of the ExampleSchema schema from the source metadata tree.

```
aws dms describe-metadata-model-children \
    --migration-project-identifier {{arn:aws:dms:us-west-2:123456789012:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS}} \
    --selection-rules '{{{"rules": [{"rule-type": "selection", "rule-id": "1", "rule-name": "1", "object-locator": {"server-name": "example-source-server.us-west-2.rds.amazonaws.com", "schema-name": "ExampleSchema"}, "rule-action": "explicit"}]}}}' \
    --origin {{SOURCE}}
```
Output:
