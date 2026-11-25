---
title: "MediaConvert examples using AWS CLI: list-jobs"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediaconvert_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaConvert examples using AWS CLI: list-jobs."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconvert-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconvert-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconvert-code-examples-16.md
---

# MediaConvert examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediaconvert_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaConvert examples using AWS CLI: list-jobs.

## list-jobs

<a name="mediaconvert_ListJobs_cli_topic"></a>

The following code example shows how to use list-jobs.

AWS CLI
To get details for all jobs in a region
The following list-jobs example requests the information for all of your jobs in the specified region.

```
aws mediaconvert list-jobs \
    --endpoint-url {{https://abcd1234.mediaconvert.region-name-1.amazonaws.com}}
```
To get your account-specific endpoint, use describe-endpoints, or send the command without the endpoint. The service returns an error and your endpoint.
Output:
