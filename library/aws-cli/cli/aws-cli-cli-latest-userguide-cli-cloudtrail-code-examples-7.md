---
title: "CloudTrail examples using AWS CLI: put-event-selectors (cont. 5)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudtrail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudTrail examples using AWS CLI: put-event-selectors (cont. 5)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudtrail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudtrail-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudtrail-code-examples-8.md
---

# CloudTrail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudtrail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudTrail examples using AWS CLI: put-event-selectors (cont. 5).

## put-event-selectors (cont. 5)

```
{
    "EventSelectors": [
        {
            "IncludeManagementEvents": true,
            "DataResources": [
                {
                    "Values": [
                        "arn:aws:s3"
                    ],
                    "Type": "AWS::S3::Object"
                },
                {
                    "Values": [
                        "arn:aws:lambda"
                    ],
                    "Type": "AWS::Lambda::Function"
                }
            ],
            "ReadWriteType": "All"
        }
    ],
    "TrailARN": "arn:aws:cloudtrail:us-west-2:123456789012:trail/TrailName2"
}
```
For more information, see [Log events by using basic event selectors](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html#creating-data-event-selectors-basic) in the *AWS CloudTrail User Guide*.
+  For API details, see [PutEventSelectors](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudtrail/put-event-selectors.html) in *AWS CLI Command Reference*.

## remove-tags

<a name="cloudtrail_RemoveTags_cli_topic"></a>

The following code example shows how to use remove-tags.

AWS CLI
To remove tags for a trail
The following remove-tags example removes the specified tags for Trail1.

```
aws cloudtrail remove-tags \
    --resource-id {{arn:aws:cloudtrail:us-west-2:123456789012:trail/Trail1}} \
    --tags-list {{Key=name}} {{Key=location}}
```
This command produces no output.
For more information, see [Managing trails with the AWS CLI](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-additional-cli-commands.html) in the *AWS CloudTrail User Guide*.
+  For API details, see [RemoveTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudtrail/remove-tags.html) in *AWS CLI Command Reference*.

## start-logging

<a name="cloudtrail_StartLogging_cli_topic"></a>

The following code example shows how to use start-logging.

AWS CLI
To start logging for a trail
The following start-logging example turns on logging for Trail1.

```
aws cloudtrail start-logging \
    --name {{Trail1}}
```
This command produces no output.
For more information, see [Managing trails with the AWS CLI](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-additional-cli-commands.html) in the *AWS CloudTrail User Guide*.
+  For API details, see [StartLogging](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudtrail/start-logging.html) in *AWS CLI Command Reference*.

## stop-logging

<a name="cloudtrail_StopLogging_cli_topic"></a>

The following code example shows how to use stop-logging.

AWS CLI
To stop logging a trail
The following stop-logging example turns off logging for Trail1.

```
aws cloudtrail stop-logging \
    --name {{Trail1}}
```
This command produces no output.
For more information, see [Turning off logging for a trail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-turning-off-logging.html) in the *AWS CloudTrail User Guide*.
+  For API details, see [StopLogging](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudtrail/stop-logging.html) in *AWS CLI Command Reference*.
