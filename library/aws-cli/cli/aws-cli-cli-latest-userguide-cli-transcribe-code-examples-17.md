---
title: "Amazon Transcribe examples using AWS CLI: start-medical-transcription-job (cont. 6)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_transcribe_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Transcribe examples using AWS CLI: start-medical-transcription-job (cont. 6)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-transcribe-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-transcribe-code-examples-16.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-transcribe-code-examples-18.md
---

# Amazon Transcribe examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_transcribe_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Transcribe examples using AWS CLI: start-medical-transcription-job (cont. 6).

## start-medical-transcription-job (cont. 6)

```
{
    "MedicalTranscriptionJobName": "vocabulary-dictation-medical-transcription-job",
    "LanguageCode": "language-code",
    "Specialty": "PRIMARYCARE",
    "Type": "DICTATION",
    "OutputBucketName":"amzn-s3-demo-bucket",
    "Media": {
        "MediaFileUri": "s3://amzn-s3-demo-bucket/your-audio-file.extension"
    },
    "Settings":{
        "VocabularyName": "cli-medical-vocab-1"
    }
}
```
Output:

```
{
    "MedicalTranscriptionJob": {
        "MedicalTranscriptionJobName": "vocabulary-dictation-medical-transcription-job",
        "TranscriptionJobStatus": "IN_PROGRESS",
        "LanguageCode": "language-code",
        "Media": {
            "MediaFileUri": "s3://amzn-s3-demo-bucket/your-audio-file.extension"
        },
        "StartTime": "2020-09-21T21:17:27.045000+00:00",
        "CreationTime": "2020-09-21T21:17:27.016000+00:00",
        "Settings": {
            "VocabularyName": "cli-medical-vocab-1"
        },
        "Specialty": "PRIMARYCARE",
        "Type": "DICTATION"
    }
}
```
For more information, see [Improving transcription accuracy with medical custom vocabularies](https://docs.aws.amazon.com/transcribe/latest/dg/vocabulary-med.html) in the *Amazon Transcribe Developer Guide*.
+  For API details, see [StartMedicalTranscriptionJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/transcribe/start-medical-transcription-job.html) in *AWS CLI Command Reference*.

## start-transcription-job

<a name="transcribe_StartTranscriptionJob_cli_topic"></a>

The following code example shows how to use start-transcription-job.

AWS CLI
Example 1: To transcribe an audio file
The following start-transcription-job example transcribes your audio file.

```
aws transcribe start-transcription-job \
    --cli-input-json {{file://myfile.json}}
```
Contents of myfile.json:

```
{
    "TranscriptionJobName": "cli-simple-transcription-job",
    "LanguageCode": "the-language-of-your-transcription-job",
    "Media": {
        "MediaFileUri": "s3://amzn-s3-demo-bucket/Amazon-S3-prefix/your-media-file-name.file-extension"
    }
}
```
Output:

```
{
    "TranscriptionJob": {
        "TranscriptionJobName": "cli-simple-transcription-job",
        "TranscriptionJobStatus": "IN_PROGRESS",
        "LanguageCode": "the-language-of-your-transcription-job",
        "Media": {
            "MediaFileUri": "s3://amzn-s3-demo-bucket/Amazon-S3-prefix/your-media-file-name.file-extension"
        },
        "StartTime": "2020-09-17T16:01:42.912000+00:00",
        "CreationTime": "2020-09-17T16:01:42.886000+00:00"
    }
}
```
For more information, see [Getting Started (AWS Command Line Interface)](https://docs.aws.amazon.com/transcribe/latest/dg/getting-started-cli.html) in the *Amazon Transcribe Developer Guide*.
Example 2: To transcribe a multi-channel audio file
The following start-transcription-job example transcribes your multi-channel audio file.

```
aws transcribe start-transcription-job \
    --cli-input-json {{file://mysecondfile.json}}
```
Contents of mysecondfile.json:

```
{
    "TranscriptionJobName": "cli-channelid-job",
    "LanguageCode": "the-language-of-your-transcription-job",
    "Media": {
        "MediaFileUri": "s3://amzn-s3-demo-bucket/Amazon-S3-prefix/your-media-file-name.file-extension"
    },
    "Settings":{
        "ChannelIdentification":true
    }
}
```
Output:
