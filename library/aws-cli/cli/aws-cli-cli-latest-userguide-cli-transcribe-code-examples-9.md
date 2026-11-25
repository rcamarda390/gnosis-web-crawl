---
title: "Amazon Transcribe examples using AWS CLI: list-medical-transcription-jobs"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_transcribe_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Transcribe examples using AWS CLI: list-medical-transcription-jobs."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-transcribe-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-transcribe-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-transcribe-code-examples-10.md
---

# Amazon Transcribe examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_transcribe_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Transcribe examples using AWS CLI: list-medical-transcription-jobs.

## list-medical-transcription-jobs

<a name="transcribe_ListMedicalTranscriptionJobs_cli_topic"></a>

The following code example shows how to use list-medical-transcription-jobs.

AWS CLI
To list your medical transcription jobs
The following list-medical-transcription-jobs example lists the medical transcription jobs associated with your AWS account and Region. To get more information about a particular transcription job, copy the value of a MedicalTranscriptionJobName parameter in the transcription output, and specify that value for the MedicalTranscriptionJobName option of the get-medical-transcription-job command. To see more of your transcription jobs, copy the value of the NextToken parameter, run the list-medical-transcription-jobs command again, and specify that value in the --next-token option.

```
aws transcribe list-medical-transcription-jobs
```
Output:
