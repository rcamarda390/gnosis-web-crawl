---
title: "Amazon Transcribe examples using AWS CLI: list-medical-vocabularies"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_transcribe_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Transcribe examples using AWS CLI: list-medical-vocabularies."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-transcribe-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-transcribe-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-transcribe-code-examples-12.md
---

# Amazon Transcribe examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_transcribe_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Transcribe examples using AWS CLI: list-medical-vocabularies.

## list-medical-vocabularies

<a name="transcribe_ListMedicalVocabularies_cli_topic"></a>

The following code example shows how to use list-medical-vocabularies.

AWS CLI
To list your medical custom vocabularies
The following list-medical-vocabularies example lists the medical custom vocabularies associated with your AWS account and Region. To get more information about a particular transcription job, copy the value of a MedicalTranscriptionJobName parameter in the transcription output, and specify that value for the MedicalTranscriptionJobName option of the get-medical-transcription-job command. To see more of your transcription jobs, copy the value of the NextToken parameter, run the list-medical-transcription-jobs command again, and specify that value in the --next-token option.

```
aws transcribe list-medical-vocabularies
```
Output:

```
{
    "Vocabularies": [
        {
            "VocabularyName": "cli-medical-vocab-2",
            "LanguageCode": "en-US",
            "LastModifiedTime": "2020-09-21T21:44:59.521000+00:00",
            "VocabularyState": "READY"
        },
        {
            "VocabularyName": "cli-medical-vocab-1",
            "LanguageCode": "en-US",
            "LastModifiedTime": "2020-09-19T23:59:04.349000+00:00",
            "VocabularyState": "READY"
        }
    ]
}
```
For more information, see [Improving transcription accuracy with medical custom vocabularies](https://docs.aws.amazon.com/transcribe/latest/dg/vocabulary-med.html) in the *Amazon Transcribe Developer Guide*.
+  For API details, see [ListMedicalVocabularies](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/transcribe/list-medical-vocabularies.html) in *AWS CLI Command Reference*.

## list-transcription-jobs

<a name="transcribe_ListTranscriptionJobs_cli_topic"></a>

The following code example shows how to use list-transcription-jobs.

AWS CLI
To list your transcription jobs
The following list-transcription-jobs example lists the transcription jobs associated with your AWS account and Region.

```
aws transcribe list-transcription-jobs
```
Output:
