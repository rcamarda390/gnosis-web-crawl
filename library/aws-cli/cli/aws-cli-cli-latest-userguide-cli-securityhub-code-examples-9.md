---
title: "Security Hub CSPM examples using AWS CLI: create-automation-rule"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Hub CSPM examples using AWS CLI: create-automation-rule."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-10.md
---

# Security Hub CSPM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Hub CSPM examples using AWS CLI: create-automation-rule.

## create-automation-rule

<a name="securityhub_CreateAutomationRule_cli_topic"></a>

The following code example shows how to use create-automation-rule.

AWS CLI
To create an automation rule
The following create-automation-rule example creates an automation rule in the current AWS account and AWS Region. Security Hub filters your findings based on the specified criteria and applies the actions to matching findings. Only the Security Hub administrator account can run this command.

```
aws securityhub create-automation-rule \
    --actions '{{[{
        "Type": "FINDING_FIELDS_UPDATE",
        "FindingFieldsUpdate": {
            "Severity": {
                "Label": "HIGH"
            },
            "Note": {
                "Text": "Known issue that is a risk. Updated by automation rules",
                "UpdatedBy": "sechub-automation"
            }
        }
    }]}}' \
    --criteria '{{{
        "SeverityLabel": [{
            "Value": "INFORMATIONAL",
            "Comparison": "EQUALS"
        }]
    }}}' \
    --description {{"A sample rule"}} \
    --no-is-terminal \
    --rule-name {{"sample rule"}} \
    --rule-order {{1}} \
    --rule-status {{"ENABLED"}}
```
Output:

```
{
    "RuleArn": "arn:aws:securityhub:us-west-2:123456789012:automation-rule/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Creating automation rules](https://docs.aws.amazon.com/securityhub/latest/userguide/create-automation-rules.html) in the *AWS Security Hub User Guide*.
+  For API details, see [CreateAutomationRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/create-automation-rule.html) in *AWS CLI Command Reference*.

## create-configuration-policy

<a name="securityhub_CreateConfigurationPolicy_cli_topic"></a>

The following code example shows how to use create-configuration-policy.

AWS CLI
To create a configuration policy
The following create-configuration-policy example creates a configuration policy with the specified settings.

```
aws securityhub create-configuration-policy \
    --name {{"SampleConfigurationPolicy"}} \
    --description {{"SampleDescription"}} \
    --configuration-policy '{{{"SecurityHub": {"ServiceEnabled": true, "EnabledStandardIdentifiers": ["arn:aws:securityhub:us-west-2::standards/aws-foundational-security-best-practices/v/1.0.0","arn:aws:securityhub:::ruleset/cis-aws-foundations-benchmark/v/1.2.0"],"SecurityControlsConfiguration":{"DisabledSecurityControlIdentifiers": ["CloudTrail.2"], "SecurityControlCustomParameters": [{"SecurityControlId": "ACM.1", "Parameters": {"daysToExpiration": {"ValueType": "CUSTOM", "Value": {"Integer": 15}}}}]}}}}}' \
    --tags '{{{"Environment": "Prod"}}}'
```
Output:
