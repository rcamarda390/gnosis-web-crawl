---
title: "MediaConvert examples using AWS CLI: create-queue"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediaconvert_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaConvert examples using AWS CLI: create-queue."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconvert-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconvert-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconvert-code-examples-8.md
---

# MediaConvert examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediaconvert_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaConvert examples using AWS CLI: create-queue.

## create-queue

<a name="mediaconvert_CreateQueue_cli_topic"></a>

The following code example shows how to use create-queue.

AWS CLI
To create a custom queue
The following create-queue example creates a custom transcoding queue.

```
aws mediaconvert create-queue \
    --endpoint-url {{https://abcd1234.mediaconvert.region-name-1.amazonaws.com}} \
    --name {{Queue1}} \
    --description {{"Keep this queue empty unless job is urgent."}}
```
To get your account-specific endpoint, use describe-endpoints, or send the command without the endpoint. The service returns an error and your endpoint.
Output:

```
{
    "Queue": {
        "Status": "ACTIVE",
        "Name": "Queue1",
        "LastUpdated": 1518034928,
        "Arn": "arn:aws:mediaconvert:region-name-1:123456789012:queues/Queue1",
        "Type": "CUSTOM",
        "CreatedAt": 1518034928,
        "Description": "Keep this queue empty unless job is urgent."
    }
}
```
For more information, see [Working with queues in AWS Elemental MediaConvert](https://docs.aws.amazon.com/mediaconvert/latest/ug/working-with-queues.html) in the *AWS Elemental MediaConvert User Guide*.
+  For API details, see [CreateQueue](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediaconvert/create-queue.html) in *AWS CLI Command Reference*.

## delete-job-template

<a name="mediaconvert_DeleteJobTemplate_cli_topic"></a>

The following code example shows how to use delete-job-template.

AWS CLI
To delete a job template
The following delete-job-template example deletes the specified custom job template.

```
aws mediaconvert delete-job-template \
    --name {{"DASH Streaming"}} \
    --endpoint-url {{https://abcd1234.mediaconvert.us-west-2.amazonaws.com}}
```
This command produces no output. Run aws mediaconvert list-job-templates to confirm that your template was deleted.
For more information, see [Working with AWS Elemental MediaConvert Job Templates](https://docs.aws.amazon.com/mediaconvert/latest/ug/working-with-job-templates.html) in the *AWS Elemental MediaConvert User Guide*.
+  For API details, see [DeleteJobTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediaconvert/delete-job-template.html) in *AWS CLI Command Reference*.

## delete-preset

<a name="mediaconvert_DeletePreset_cli_topic"></a>

The following code example shows how to use delete-preset.

AWS CLI
To delete a custom on-demand queue
The following delete-preset example deletes the specified custom preset.

```
aws mediaconvert delete-preset \
    --name {{SimpleMP4}} \
    --endpoint-url  {{https://abcd1234.mediaconvert.us-west-2.amazonaws.com}}
```
This command produces no output. Run aws mediaconvert list-presets to confirm that your preset was deleted.
For more information, see [Working with AWS Elemental MediaConvert Output Presets](https://docs.aws.amazon.com/mediaconvert/latest/ug/working-with-presets.html) in the *AWS Elemental MediaConvert User Guide*.
+  For API details, see [DeletePreset](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediaconvert/delete-preset.html) in *AWS CLI Command Reference*.

## delete-queue

<a name="mediaconvert_DeleteQueue_cli_topic"></a>

The following code example shows how to use delete-queue.

AWS CLI
To delete a custom on-demand queue
The following delete-queue example deletes the specified custom on-demand queue.
You can't delete your default queue. You can't delete a reserved queue that has an active pricing plan or that contains unprocessed jobs.

```
aws mediaconvert delete-queue \
    --name {{Customer1}} \
    --endpoint-url {{https://abcd1234.mediaconvert.us-west-2.amazonaws.com}}
```
This command produces no output. Run aws mediaconvert list-queues to confirm that your queue was deleted.
For more information, see [Working with AWS Elemental MediaConvert Queues](https://docs.aws.amazon.com/mediaconvert/latest/ug/working-with-queues.html) in the *AWS Elemental MediaConvert User Guide*.
+  For API details, see [DeleteQueue](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediaconvert/delete-queue.html) in *AWS CLI Command Reference*.
