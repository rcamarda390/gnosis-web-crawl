---
title: "AWS Config examples using AWS CLI: describe-config-rule-evaluation-status"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_config-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Config examples using AWS CLI: describe-config-rule-evaluation-status."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples-4.md
---

# AWS Config examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_config-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Config examples using AWS CLI: describe-config-rule-evaluation-status.

## describe-config-rule-evaluation-status

<a name="config-service_DescribeConfigRuleEvaluationStatus_cli_topic"></a>

The following code example shows how to use describe-config-rule-evaluation-status.

AWS CLI
To get status information for an AWS Config rule
The following describe-config-rule-evaluation-status example returns the status information for an AWS Config rule named MyConfigRule.

```
aws configservice describe-config-rule-evaluation-status \
    --config-rule-names {{MyConfigRule}}
```
Output:

```
{
    "ConfigRulesEvaluationStatus": [
        {
            "ConfigRuleArn": "arn:aws:config:us-west-2:123456789012:config-rule/config-rule-abcdef",
            "FirstActivatedTime": 1450311703.844,
            "ConfigRuleId": "config-rule-abcdef",
            "LastSuccessfulInvocationTime": 1450314643.156,
            "ConfigRuleName": "MyConfigRule"
        }
    ]
}
```
For more information, see [Evaluating Your Resources with AWS Config Rules](https://docs.aws.amazon.com/config/latest/developerguide/evaluating-your-resources.html) in the *AWS Config Developer Guide*.
+  For API details, see [DescribeConfigRuleEvaluationStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/configservice/describe-config-rule-evaluation-status.html) in *AWS CLI Command Reference*.

## describe-config-rules

<a name="config-service_DescribeConfigRules_cli_topic"></a>

The following code example shows how to use describe-config-rules.

AWS CLI
To get details for an AWS Config rule
The following describe-config-rules example returns details for an AWS Config rule named InstanceTypesAreT2micro.

```
aws configservice describe-config-rules \
    --config-rule-names {{InstanceTypesAreT2micro}}
```
Output:

```
{
    "ConfigRules": [
        {
            "ConfigRuleState": "ACTIVE",
            "Description": "Evaluates whether EC2 instances are the t2.micro type.",
            "ConfigRuleName": "InstanceTypesAreT2micro",
            "ConfigRuleArn": "arn:aws:config:us-west-2:123456789012:config-rule/config-rule-abcdef",
            "Source": {
                "Owner": "CUSTOM_LAMBDA",
                "SourceIdentifier": "arn:aws:lambda:us-west-2:123456789012:function:InstanceTypeCheck",
                "SourceDetails": [
                    {
                        "EventSource": "aws.config",
                        "MessageType": "ConfigurationItemChangeNotification"
                    }
                ]
            },
            "InputParameters": "{\"desiredInstanceType\":\"t2.micro\"}",
            "Scope": {
                "ComplianceResourceTypes": [
                    "AWS::EC2::Instance"
                ]
            },
            "ConfigRuleId": "config-rule-abcdef"
        }
    ]
}
```
For more information, see [Components of an AWS Config Rule](https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config_components.html) in the *AWS Config Developer Guide*.
+  For API details, see [DescribeConfigRules](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/configservice/describe-config-rules.html) in *AWS CLI Command Reference*.
