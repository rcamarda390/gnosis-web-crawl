---
title: "Amazon Transcribe examples using AWS CLI: update-medical-vocabulary"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_transcribe_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Transcribe examples using AWS CLI: update-medical-vocabulary."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-transcribe-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-transcribe-code-examples-21.md
---

# Amazon Transcribe examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_transcribe_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Transcribe examples using AWS CLI: update-medical-vocabulary.

## update-medical-vocabulary

<a name="transcribe_UpdateMedicalVocabulary_cli_topic"></a>

The following code example shows how to use update-medical-vocabulary.

AWS CLI
To update a medical custom vocabulary with new terms.
The following update-medical-vocabulary example replaces the terms used in a medical custom vocabulary with the new ones. Prerequisite: to replace the terms in a medical custom vocabulary, you need a file with new terms.

```
aws transcribe update-medical-vocabulary \
    --vocabulary-file-uri {{s3://amzn-s3-demo-bucket/Amazon-S3-Prefix/medical-custom-vocabulary.txt}} \
    --vocabulary-name {{medical-custom-vocabulary}} \
    --{{language}}-code language
```
Output:

```
{
    "VocabularyName": "medical-custom-vocabulary",
    "LanguageCode": "en-US",
    "VocabularyState": "PENDING"
}
```
For more information, see [Medical Custom Vocabularies](https://docs.aws.amazon.com/transcribe/latest/dg/how-vocabulary.html) in the *Amazon Transcribe Developer Guide*.
+  For API details, see [UpdateMedicalVocabulary](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/transcribe/update-medical-vocabulary.html) in *AWS CLI Command Reference*.

## update-vocabulary-filter

<a name="transcribe_UpdateVocabularyFilter_cli_topic"></a>

The following code example shows how to use update-vocabulary-filter.

AWS CLI
To replace the words in a vocabulary filter
The following update-vocabulary-filter example replaces the words in a vocabulary filter with new ones. Prerequisite: To update a vocabulary filter with the new words, you must have those words saved as a text file.

```
aws transcribe update-vocabulary-filter \
    --vocabulary-filter-file-uri {{s3://amzn-s3-demo-bucket/Amazon-S3-Prefix/your-text-file-to-update-your-vocabulary-filter.txt}} \
    --{{vocabulary-filter-name}} vocabulary-filter-name
```
Output:

```
{
    "VocabularyFilterName": "vocabulary-filter-name",
    "LanguageCode": "language-code",
    "LastModifiedTime": "2020-09-23T18:40:35.139000+00:00"
}
```
For more information, see [Using custom vocabulary filters to delete, mask, or flag words](https://docs.aws.amazon.com/transcribe/latest/dg/vocabulary-filtering.html) in the *Amazon Transcribe Developer Guide*.
+  For API details, see [UpdateVocabularyFilter](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/transcribe/update-vocabulary-filter.html) in *AWS CLI Command Reference*.

## update-vocabulary

<a name="transcribe_UpdateVocabulary_cli_topic"></a>

The following code example shows how to use update-vocabulary.

AWS CLI
To update a custom vocabulary with new terms.
The following update-vocabulary example overwrites the terms used to create a custom vocabulary with the new ones that you provide. Prerequisite: to replace the terms in a custom vocabulary, you need a file with new terms.

```
aws transcribe update-vocabulary \
    --vocabulary-file-uri {{s3://amzn-s3-demo-bucket/Amazon-S3-Prefix/custom-vocabulary.txt}} \
    --vocabulary-name {{custom-vocabulary}} \
    --{{language-code}} language-code
```
Output:

```
{
    "VocabularyName": "custom-vocabulary",
    "LanguageCode": "language",
    "VocabularyState": "PENDING"
}
```
For more information, see [Custom Vocabularies](https://docs.aws.amazon.com/transcribe/latest/dg/how-vocabulary.html) in the *Amazon Transcribe Developer Guide*.
+  For API details, see [UpdateVocabulary](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/transcribe/update-vocabulary.html) in *AWS CLI Command Reference*.
