---
title: "Security Hub CSPM examples using AWS CLI: batch-import-findings"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Hub CSPM examples using AWS CLI: batch-import-findings."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-7.md
---

# Security Hub CSPM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Hub CSPM examples using AWS CLI: batch-import-findings.

## batch-import-findings

<a name="securityhub_BatchImportFindings_cli_topic"></a>

The following code example shows how to use batch-import-findings.

AWS CLI
To update a finding
The following batch-import-findings example updates a finding.

```
aws securityhub batch-import-findings \
    --findings '
        {{[{
            "AwsAccountId": "123456789012",
            "CreatedAt": "2020-05-27T17:05:54.832Z",
            "Description": "Vulnerability in a CloudTrail trail",
            "FindingProviderFields": {
                "Severity": {
                    "Label": "LOW",
                    "Original": "10"
                },
                "Types": [
                    "Software and Configuration Checks/Vulnerabilities/CVE"
                ]
            },
            "GeneratorId": "TestGeneratorId",
            "Id": "Id1",
            "ProductArn": "arn:aws:securityhub:us-west-2:123456789012:product/123456789012/default",
            "Resources": [
                {
                    "Id": "arn:aws:cloudtrail:us-west-2:123456789012:trail/TrailName",
                    "Partition": "aws",
                    "Region": "us-west-2",
                    "Type": "AwsCloudTrailTrail"
                }
            ],
            "SchemaVersion": "2018-10-08",
            "Title": "CloudTrail trail vulnerability",
            "UpdatedAt": "2020-06-02T16:05:54.832Z"
        }]}}'
```
Output:

```
{
    "FailedCount": 0,
    "SuccessCount": 1,
    "FailedFindings": []
}
```
For more information, see [Using BatchImportFindings to create and update findings](https://docs.aws.amazon.com/securityhub/latest/userguide/finding-update-batchimportfindings.html) in the *AWS Security Hub User Guide*.
+  For API details, see [BatchImportFindings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/batch-import-findings.html) in *AWS CLI Command Reference*.

## batch-update-automation-rules

<a name="securityhub_BatchUpdateAutomationRules_cli_topic"></a>

The following code example shows how to use batch-update-automation-rules.

AWS CLI
To update automation rules
The following batch-update-automation-rules example updates the specified automation rule. You can update one or more rules with a single command. Only the Security Hub administrator account can run this command.

```
aws securityhub batch-update-automation-rules \
    --update-automation-rules-request-items '{{[
        {
            "Actions": [{
                "Type": "FINDING_FIELDS_UPDATE",
                "FindingFieldsUpdate": {
                    "Note": {
                        "Text": "Known issue that is a risk",
                        "UpdatedBy": "sechub-automation"
                    },
                    "Workflow": {
                        "Status": "NEW"
                    }
                }
            }],
            "Criteria": {
                "SeverityLabel": [{
                    "Value": "LOW",
                    "Comparison": "EQUALS"
                }]
            },
            "RuleArn": "arn:aws:securityhub:us-west-2:123456789012:automation-rule/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "RuleOrder": 1,
            "RuleStatus": "DISABLED"
        }
    ]}}'
```
Output:

```
{
    "ProcessedAutomationRules": [
        "arn:aws:securityhub:us-west-2:123456789012:automation-rule/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
    ],
    "UnprocessedAutomationRules": []
}
```
For more information, see [Editing automation rules](https://docs.aws.amazon.com/securityhub/latest/userguide/edit-automation-rules.html) in the *AWS Security Hub User Guide*.
+  For API details, see [BatchUpdateAutomationRules](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/batch-update-automation-rules.html) in *AWS CLI Command Reference*.
