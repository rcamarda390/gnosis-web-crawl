---
title: "list-enabled-controls: Note"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-enabled-controls.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use list-enabled-controls: Note."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-list-enabled-controls.md
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-list-enabled-controls-3.md
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-list-enabled-controls-5.md
---

# list-enabled-controls

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-enabled-controls.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use list-enabled-controls: Note.

## Note

To use the following examples, you must have the AWS CLI installed and configured. See the [Getting started guide](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-getting-started.md) in the AWS CLI User Guide for more information.

Unless otherwise stated, all examples have unix-like quotation rules. These examples will need to be adapted to your terminal’s quoting rules. See [Using quotation marks with strings](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-quoting-strings.md) in the AWS CLI User Guide .

To list Control Tower enabled controls

The following list-enabled-controls example gets details of AWS Control Tower enabled controls.

```
aws controltower list-enabled-controls \
    --target-identifier arn:aws:organizations::123456789012:ou/o-s64ryxxxxx/ou-oqxx-i5wnxxxx

```

Output:

```
{
    "enabledControls": [
        {
            "arn": "arn:aws:controltower:us-west-2:123456789012:enabledcontrol/26RGJRSLXCP1KW8D",
            "controlIdentifier": "arn:aws:controltower:us-west-2::control/AWS-GR_CLOUDTRAIL_CHANGE_PROHIBITED",
            "driftStatusSummary": {
                "driftStatus": "NOT_CHECKING"
            },
            "statusSummary": {
                "status": "SUCCEEDED"
            },
            "targetIdentifier": "arn:aws:organizations::123456789012:ou/o-s64ryxxxxx/ou-oqxx-i5wnxxxx"
        },
        {
            "arn": "arn:aws:controltower:us-west-2:123456789012:enabledcontrol/18AY24CWKM6IVSLU",
            "controlIdentifier": "arn:aws:controltower:us-west-2::control/AWS-GR_CLOUDTRAIL_CLOUDWATCH_LOGS_ENABLED",
            "driftStatusSummary": {
                "driftStatus": "NOT_CHECKING"
            },
            "statusSummary": {
                "status": "SUCCEEDED"
            },
            "targetIdentifier": "arn:aws:organizations::123456789012:ou/o-s64ryxxxxx/ou-oqxx-i5wnxxxx"
        }
    ]
}

```

## Note (cont. 1)

For more information, see [About controls in AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/controlreference/controls.html) in the AWS Control Tower User Guide.

## Output

enabledControls -> (list)

Lists the controls enabled by Amazon Web Services Control Tower on the specified organizational unit and the accounts it contains.

(structure)

Returns a summary of information about an enabled control.

arn -> (string)

The ARN of the enabled control.

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

controlIdentifier -> (string)

The controlIdentifier of the enabled control.

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

targetIdentifier -> (string)

The ARN of the organizational unit.

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

statusSummary -> (structure)

A short description of the status of the enabled control.

status -> (string)

The deployment status of the enabled resource.

Valid values:
- SUCCEEDED : The EnabledControl or EnabledBaseline configuration was deployed successfully.
- UNDER_CHANGE : The EnabledControl or EnabledBaseline configuration is changing.
- FAILED : The EnabledControl or EnabledBaseline configuration failed to deploy.

Possible values:
- SUCCEEDED
- FAILED
- UNDER_CHANGE

lastOperationIdentifier -> (string)

The last operation identifier for the enabled resource.

Constraints:
- min: 36
- max: 36
- pattern: [a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}

driftStatusSummary -> (structure)

The drift status of the enabled control.

driftStatus -> (string)

The drift status of the enabled control.
