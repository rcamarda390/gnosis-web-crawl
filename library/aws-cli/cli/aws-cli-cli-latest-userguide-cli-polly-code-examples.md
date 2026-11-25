---
title: "Amazon Polly examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_polly_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Polly examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-polly-code-examples-2.md
---

# Amazon Polly examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_polly_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Polly examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon Polly.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## delete-lexicon

<a name="polly_DeleteLexicon_cli_topic"></a>

The following code example shows how to use delete-lexicon.

AWS CLI
To delete a lexicon
The following delete-lexicon example deletes the specified lexicon.

```
aws polly delete-lexicon \
    --name {{w3c}}
```
This command produces no output.
For more information, see [Managing lexicons](https://docs.aws.amazon.com/polly/latest/dg/managing-lexicons.html) in the *Amazon Polly Developer Guide*.
+  For API details, see [DeleteLexicon](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/polly/delete-lexicon.html) in *AWS CLI Command Reference*.

## get-lexicon

<a name="polly_GetLexicon_cli_topic"></a>

The following code example shows how to use get-lexicon.

AWS CLI
To retrieve the content of a lexicon
The following get-lexicon example retrieves the content of the specified pronunciation lexicon.

```
aws polly get-lexicon \
    --name {{w3c}}
```
Output:

```
{
    "Lexicon": {
        "Content": "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<lexicon version=\"1.0\" \n      xmlns=    \"http://www.w3.org/2005/01/pronunciation-lexicon\"\n      xmlns:xsi=\"http://www.w3.org/2001/XMLSchema-instance\" \n          xsi:schemaLocation=\"http://www.w3.org/2005/01/pronunciation-lexicon \n        http://www.w3.org/TR/2007/CR-pronunciation-    lexicon-20071212/pls.xsd\"\n      alphabet=\"ipa\" \n      xml:lang=\"en-US\">\n  <lexeme>\n    <grapheme>W3C</grapheme>\n        <alias>World Wide Web Consortium</alias>\n  </lexeme>\n</lexicon>\n",
        "Name": "w3c"
    },
    "LexiconAttributes": {
        "Alphabet": "ipa",
        "LanguageCode": "en-US",
        "LastModified": 1603908910.99,
        "LexiconArn": "arn:aws:polly:us-west-2:123456789012:lexicon/w3c",
        "LexemesCount": 1,
        "Size": 492
    }
}
```
For more information, see [Managing lexicons](https://docs.aws.amazon.com/polly/latest/dg/managing-lexicons.html) in the *Amazon Polly Developer Guide*.
+  For API details, see [GetLexicon](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/polly/get-lexicon.html) in *AWS CLI Command Reference*.

## get-speech-synthesis-task

<a name="polly_GetSpeechSynthesisTask_cli_topic"></a>

The following code example shows how to use get-speech-synthesis-task.

AWS CLI
To get information about a speech synthesis task
The following get-speech-synthesis-task example retrieves information about the specified speech synthesis task.

```
aws polly get-speech-synthesis-task \
    --task-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "SynthesisTask": {
        "TaskId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "TaskStatus": "completed",
        "OutputUri": "https://s3.us-west-2.amazonaws.com/amzn-s3-demo-bucket/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111.mp3",
        "CreationTime": 1603911042.689,
        "RequestCharacters": 1311,
        "OutputFormat": "mp3",
        "TextType": "text",
        "VoiceId": "Joanna"
    }
}
```
For more information, see [Creating long audio files](https://docs.aws.amazon.com/polly/latest/dg/longer-console.html) in the *Amazon Polly Developer Guide*.
+  For API details, see [GetSpeechSynthesisTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/polly/get-speech-synthesis-task.html) in *AWS CLI Command Reference*.
