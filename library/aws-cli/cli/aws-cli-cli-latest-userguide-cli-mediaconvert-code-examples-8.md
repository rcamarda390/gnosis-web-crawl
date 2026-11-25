---
title: "MediaConvert examples using AWS CLI: describe-endpoints"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediaconvert_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaConvert examples using AWS CLI: describe-endpoints."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconvert-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconvert-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconvert-code-examples-9.md
---

# MediaConvert examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediaconvert_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaConvert examples using AWS CLI: describe-endpoints.

## describe-endpoints

<a name="mediaconvert_DescribeEndpoints_cli_topic"></a>

The following code example shows how to use describe-endpoints.

AWS CLI
To get your account-specific endpoint
The following describe-endpoints example retrieves the endpoint that you need to send any other request to the service.

```
aws mediaconvert describe-endpoints
```
Output:

```
{
    "Endpoints": [
        {
            "Url": "https://abcd1234.mediaconvert.region-name-1.amazonaws.com"
        }
    ]
}
```
For more information, see [Getting started with MediaConvert](https://docs.aws.amazon.com/mediaconvert/latest/ug/getting-started.html) in the *AWS Elemental MediaConvert User Guide*.
+  For API details, see [DescribeEndpoints](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediaconvert/describe-endpoints.html) in *AWS CLI Command Reference*.

## get-job-template

<a name="mediaconvert_GetJobTemplate_cli_topic"></a>

The following code example shows how to use get-job-template.

AWS CLI
To get details for a job template
The following get-job-template example displays the JSON definition of the specified custom job template.

```
aws mediaconvert get-job-template \
    --name {{"DASH Streaming"}} \
    --endpoint-url {{https://abcd1234.mediaconvert.us-west-2.amazonaws.com}}
```
Output:
