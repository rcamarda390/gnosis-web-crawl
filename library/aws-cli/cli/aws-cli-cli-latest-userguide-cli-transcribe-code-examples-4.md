---
title: "Amazon Transcribe examples using AWS CLI: delete-transcription-job"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_transcribe_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Transcribe examples using AWS CLI: delete-transcription-job."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-transcribe-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-transcribe-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-transcribe-code-examples-5.md
---

# Amazon Transcribe examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_transcribe_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Transcribe examples using AWS CLI: delete-transcription-job.

## delete-transcription-job

<a name="transcribe_DeleteTranscriptionJob_cli_topic"></a>

The following code example shows how to use delete-transcription-job.

AWS CLI
To delete one of your transcription jobs
The following delete-transcription-job example deletes one of your transcription jobs.

```
aws transcribe delete-transcription-job \
    --transcription-job-name {{your-transcription-job}}
```
This command produces no output.
For more information, see [DeleteTranscriptionJob](https://docs.aws.amazon.com/transcribe/latest/dg/API_DeleteTranscriptionJob.html) in the *Amazon Transcribe Developer Guide*.
+  For API details, see [DeleteTranscriptionJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/transcribe/delete-transcription-job.html) in *AWS CLI Command Reference*.

## delete-vocabulary-filter

<a name="transcribe_DeleteVocabularyFilter_cli_topic"></a>

The following code example shows how to use delete-vocabulary-filter.

AWS CLI
To delete a vocabulary filter
The following delete-vocabulary-filter example deletes a vocabulary filter.

```
aws transcribe delete-vocabulary-filter \
    --{{vocabulary-filter-name}} vocabulary-filter-name
```
This command produces no output.
For more information, see [Using custom vocabulary filters to delete, mask, or flag words](https://docs.aws.amazon.com/transcribe/latest/dg/vocabulary-filtering.html) in the *Amazon Transcribe Developer Guide*.
+  For API details, see [DeleteVocabularyFilter](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/transcribe/delete-vocabulary-filter.html) in *AWS CLI Command Reference*.

## delete-vocabulary

<a name="transcribe_DeleteVocabulary_cli_topic"></a>

The following code example shows how to use delete-vocabulary.

AWS CLI
To delete a custom vocabulary
The following delete-vocabulary example deletes a custom vocabulary.

```
aws transcribe delete-vocabulary \
    --{{vocabulary-name}} vocabulary-name
```
This command produces no output.
For more information, see [Custom Vocabularies](https://docs.aws.amazon.com/transcribe/latest/dg/how-vocabulary.html) in the *Amazon Transcribe Developer Guide*.
+  For API details, see [DeleteVocabulary](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/transcribe/delete-vocabulary.html) in *AWS CLI Command Reference*.
