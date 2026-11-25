---
title: "MediaConvert examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediaconvert_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaConvert examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconvert-code-examples-2.md
---

# MediaConvert examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediaconvert_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaConvert examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with MediaConvert.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## cancel-job

<a name="mediaconvert_CancelJob_cli_topic"></a>

The following code example shows how to use cancel-job.

AWS CLI
To cancel a job that is in a queue
The following cancel-job example cancels the job with ID 1234567891234-abc123. You can't cancel a job that the service has started processing.

```
aws mediaconvert cancel-job \
    --endpoint-url {{https://abcd1234.mediaconvert.region-name-1.amazonaws.com}} \
    --id {{1234567891234-abc123}}
```
This command produces no output.
To get your account-specific endpoint, use describe-endpoints, or send the command without the endpoint. The service returns an error and your endpoint.
For more information, see [Working with jobs](https://docs.aws.amazon.com/mediaconvert/latest/ug/working-with-jobs.html) in the *AWS Elemental MediaConvert User Guide*.
+  For API details, see [CancelJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediaconvert/cancel-job.html) in *AWS CLI Command Reference*.

## create-job-template

<a name="mediaconvert_CreateJobTemplate_cli_topic"></a>

The following code example shows how to use create-job-template.

AWS CLI
To create a job template
The following create-job-template example creates a job template with the transcoding settings that are specified in the file job-template.json that resides on your system.

```
aws mediaconvert create-job-template \
    --endpoint-url {{https://abcd1234.mediaconvert.region-name-1.amazonaws.com}} \
    --name {{JobTemplate1}} \
    --cli-input-json {{file://~/job-template.json}}
```
Contents of job-template.json:
