---
title: "Amazon Polly examples using AWS CLI: list-lexicons"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_polly_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Polly examples using AWS CLI: list-lexicons."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-polly-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-polly-code-examples-3.md
---

# Amazon Polly examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_polly_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Polly examples using AWS CLI: list-lexicons.

## list-lexicons

<a name="polly_ListLexicons_cli_topic"></a>

The following code example shows how to use list-lexicons.

AWS CLI
To list your lexicons
The following list-lexicons example lists your pronunciation lexicons.

```
aws polly list-lexicons
```
Output:

```
{
    "Lexicons": [
        {
            "Name": "w3c",
            "Attributes": {
                "Alphabet": "ipa",
                "LanguageCode": "en-US",
                "LastModified": 1603908910.99,
                "LexiconArn": "arn:aws:polly:us-west-2:123456789012:lexicon/w3c",
                "LexemesCount": 1,
                "Size": 492
            }
        }
    ]
}
```
For more information, see [Managing lexicons](https://docs.aws.amazon.com/polly/latest/dg/managing-lexicons.html) in the *Amazon Polly Developer Guide*.
+  For API details, see [ListLexicons](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/polly/list-lexicons.html) in *AWS CLI Command Reference*.

## list-speech-synthesis-tasks

<a name="polly_ListSpeechSynthesisTasks_cli_topic"></a>

The following code example shows how to use list-speech-synthesis-tasks.

AWS CLI
To list your speech synthesis tasks
The following list-speech-synthesis-tasks example lists your speech synthesis tasks.

```
aws polly list-speech-synthesis-tasks
```
Output:

```
{
    "SynthesisTasks": [
        {
            "TaskId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "TaskStatus": "completed",
            "OutputUri": "https://s3.us-west-2.amazonaws.com/amzn-s3-demo-bucket/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111.mp3",
            "CreationTime": 1603911042.689,
            "RequestCharacters": 1311,
            "OutputFormat": "mp3",
            "TextType": "text",
            "VoiceId": "Joanna"
        }
    ]
}
```
For more information, see [Creating long audio files](https://docs.aws.amazon.com/polly/latest/dg/longer-console.html) in the *Amazon Polly Developer Guide*.
+  For API details, see [ListSpeechSynthesisTasks](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/polly/list-speech-synthesis-tasks.html) in *AWS CLI Command Reference*.

## put-lexicon

<a name="polly_PutLexicon_cli_topic"></a>

The following code example shows how to use put-lexicon.

AWS CLI
To store a lexicon
The following put-lexicon example stores the specified pronunciation lexicon. The example.pls file specifies a W3C PLS-compliant lexicon.

```
aws polly put-lexicon \
    --name {{w3c}} \
    --content {{file://example.pls}}
```
Contents of example.pls:

```
<?xml version="1.0" encoding="UTF-8"?>
<lexicon version="1.0"
    xmlns="http://www.w3.org/2005/01/pronunciation-lexicon"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://www.w3.org/2005/01/pronunciation-lexicon
        http://www.w3.org/TR/2007/CR-pronunciation-lexicon-20071212/pls.xsd"
    alphabet="ipa"
    xml:lang="en-US">
    <lexeme>
        <grapheme>W3C</grapheme>
        <alias>World Wide Web Consortium</alias>
    </lexeme>
</lexicon>
```
This command produces no output.
For more information, see [Managing lexicons](https://docs.aws.amazon.com/polly/latest/dg/managing-lexicons.html) in the *Amazon Polly Developer Guide*.
+  For API details, see [PutLexicon](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/polly/put-lexicon.html) in *AWS CLI Command Reference*.
