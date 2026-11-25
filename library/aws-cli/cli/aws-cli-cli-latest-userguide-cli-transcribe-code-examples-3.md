---
title: "Amazon Transcribe examples using AWS CLI: create-vocabulary"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_transcribe_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Transcribe examples using AWS CLI: create-vocabulary."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-transcribe-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-transcribe-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-transcribe-code-examples-4.md
---

# Amazon Transcribe examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_transcribe_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Transcribe examples using AWS CLI: create-vocabulary.

## create-vocabulary

<a name="transcribe_CreateVocabulary_cli_topic"></a>

The following code example shows how to use create-vocabulary.

AWS CLI
To create a custom vocabulary
The following create-vocabulary example creates a custom vocabulary. To create a custom vocabulary, you must have created a text file with all the terms that you want to transcribe more accurately. For vocabulary-file-uri, specify the Amazon Simple Storage Service (Amazon S3) URI of that text file. For language-code, specify a language code corresponding to the language of your custom vocabulary. For vocabulary-name, specify what you want to call your custom vocabulary.

```
aws transcribe create-vocabulary \
    --{{language-code}} language-code \
    --vocabulary-name {{cli-vocab-example}} \
    --vocabulary-file-uri {{s3://amzn-s3-demo-bucket/Amazon-S3-prefix/the-text-file-for-the-custom-vocabulary.txt}}
```
Output:

```
{
    "VocabularyName": "cli-vocab-example",
    "LanguageCode": "language-code",
    "VocabularyState": "PENDING"
}
```
For more information, see [Custom Vocabularies](https://docs.aws.amazon.com/transcribe/latest/dg/how-vocabulary.html) in the *Amazon Transcribe Developer Guide*.
+  For API details, see [CreateVocabulary](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/transcribe/create-vocabulary.html) in *AWS CLI Command Reference*.

## delete-language-model

<a name="transcribe_DeleteLanguageModel_cli_topic"></a>

The following code example shows how to use delete-language-model.

AWS CLI
To delete a custom language model
The following delete-language-model example deletes a custom language model.

```
aws transcribe delete-language-model \
    --{{model-name}} model-name
```
This command produces no output.
For more information, see [Improving Domain-Specific Transcription Accuracy with Custom Language Models](https://docs.aws.amazon.com/transcribe/latest/dg/custom-language-models.html) in the *Amazon Transcribe Developer Guide*.
+  For API details, see [DeleteLanguageModel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/transcribe/delete-language-model.html) in *AWS CLI Command Reference*.

## delete-medical-transcription-job

<a name="transcribe_DeleteMedicalTranscriptionJob_cli_topic"></a>

The following code example shows how to use delete-medical-transcription-job.

AWS CLI
To delete a medical transcription job
The following delete-medical-transcription-job example deletes a medical transcription job.

```
aws transcribe delete-medical-transcription-job \
    --{{medical-transcription-job-name}} medical-transcription-job-name
```
This command produces no output.
For more information, see [DeleteMedicalTranscriptionJob](https://docs.aws.amazon.com/transcribe/latest/dg/API_DeleteMedicalTranscriptionJob.html) in the *Amazon Transcribe Developer Guide*.
+  For API details, see [DeleteMedicalTranscriptionJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/transcribe/delete-medical-transcription-job.html) in *AWS CLI Command Reference*.

## delete-medical-vocabulary

<a name="transcribe_DeleteMedicalVocabulary_cli_topic"></a>

The following code example shows how to use delete-medical-vocabulary.

AWS CLI
To delete a medical custom vocabulary
The following delete-medical-vocabulary example deletes a medical custom vocabulary. For vocabulary-name, specify the name of the medical custom vocabulary.

```
aws transcribe delete-medical-vocabulary \
    --vocabulary-name {{medical-custom-vocabulary-name}}
```
This command produces no output.
For more information, see [Improving transcription accuracy with medical custom vocabularies](https://docs.aws.amazon.com/transcribe/latest/dg/vocabulary-med.html) in the *Amazon Transcribe Developer Guide*.
+  For API details, see [DeleteMedicalVocabulary](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/transcribe/delete-medical-vocabulary.html) in *AWS CLI Command Reference*.
