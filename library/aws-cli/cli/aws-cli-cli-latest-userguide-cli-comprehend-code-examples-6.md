---
title: "Amazon Comprehend examples using AWS CLI: batch-detect-syntax (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Comprehend examples using AWS CLI: batch-detect-syntax (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples-7.md
---

# Amazon Comprehend examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Comprehend examples using AWS CLI: batch-detect-syntax (cont. 2).

## batch-detect-syntax (cont. 2)

For more information, see [Syntax Analysis](https://docs.aws.amazon.com/comprehend/latest/dg/how-syntax.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [BatchDetectSyntax](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/batch-detect-syntax.html) in *AWS CLI Command Reference*.

## batch-detect-targeted-sentiment

<a name="comprehend_BatchDetectTargetedSentiment_cli_topic"></a>

The following code example shows how to use batch-detect-targeted-sentiment.

AWS CLI
To detect the sentiment and each named entity for multiple input texts
The following batch-detect-targeted-sentiment example analyzes multiple input texts and returns the named entities along with the prevailing sentiment attached to each entity. The pre-trained model's confidence score is also output for each prediction.

```
aws compreh{{en}}d batch-detect-targeted-sentiment \
    --language-code en \
    --text-list {{"That movie was really boring, the original was way more entertaining"}} {{"The trail is extra beautiful today."}} {{"My meal was just okay."}}
```
Output:
