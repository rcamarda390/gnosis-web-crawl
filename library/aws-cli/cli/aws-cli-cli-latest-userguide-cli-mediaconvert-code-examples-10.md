---
title: "MediaConvert examples using AWS CLI: get-job"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediaconvert_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaConvert examples using AWS CLI: get-job."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconvert-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconvert-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconvert-code-examples-11.md
---

# MediaConvert examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediaconvert_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaConvert examples using AWS CLI: get-job.

## get-job

<a name="mediaconvert_GetJob_cli_topic"></a>

The following code example shows how to use get-job.

AWS CLI
To get details for a particular job
The following get-job example requests the information for the job with ID 1234567890987-1ab2c3, which in this example ended in an error.

```
aws mediaconvert get-job \
    --endpoint-url {{https://abcd1234.mediaconvert.region-name-1.amazonaws.com}} \
    --id {{1234567890987-1ab2c3}}
```
To get your account-specific endpoint, use describe-endpoints, or send the command without the endpoint. The service returns an error and your endpoint.
If your request is successful, the service returns a JSON file with job information, including job settings, any returned errors, and other job data.
Output:

## get-job (cont. 1)

```
{
    "Job": {
        "Status": "ERROR",
        "Queue": "arn:aws:mediaconvert:region-name-1:123456789012:queues/Queue1",
        "Settings": {
            "Inputs": [
                {
                    "FileInput": "s3://amzn-s3-demo-bucket/file-name.mp4"
                }
            ],
            "OutputGroups": [
                {
                    "Name": "File Group",
                    "OutputGroupSettings": {
                        "Type": "FILE_GROUP_SETTINGS",
                        "FileGroupSettings": {
                            "Destination": "s3://amzn-s3-demo-bucket/output/"
                        }
                    },
                    "Outputs": [
                        {
                            "Extension": "mp4",
                            "NameModifier": "_720p",
                            "Preset": "System-Generic_Hd_Mp4_Avc_Aac_16x9_Sdr_1280x720p_30Hz_5Mbps_Qvbr_Vq9"
                        }
                    ]
                }
            ]
        },
        "ErrorMessage": "Unable to open input file [s3://amzn-s3-demo-bucket/file-name.mp4]: [Failed probe/open: [Failed to read data: AssumeRole failed]]",
        "ErrorCode": 1434,
        "Role": "arn:aws:iam::123456789012:role/MediaConvertServiceRole",
        "Arn": "arn:aws:mediaconvert:us-west-2:123456789012:jobs/1234567890987-1ab2c3",
        "UserMetadata": {},
        "Timing": {
            "FinishTime": 1517442131,
            "SubmitTime": 1517442103,
            "StartTime": 1517442104
        },
        "Id": "1234567890987-1ab2c3",
        "CreatedAt": 1517442103
    }
}
```
For more information, see [Working with jobs](https://docs.aws.amazon.com/mediaconvert/latest/ug/working-with-jobs.html) in the *AWS Elemental MediaConvert User Guide*.
+  For API details, see [GetJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediaconvert/get-job.html) in *AWS CLI Command Reference*.

## get-preset

<a name="mediaconvert_GetPreset_cli_topic"></a>

The following code example shows how to use get-preset.

AWS CLI
To get details for a particular preset
The following get-preset example requests the JSON definition of the specified custom preset.

```
aws mediaconvert get-preset \
    --name {{SimpleMP4}} \
    --endpoint-url {{https://abcd1234.mediaconvert.us-west-2.amazonaws.com}}
```
Output:
