---
title: "Amazon Comprehend Medical examples using AWS CLI: infer-rx-norm (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehendmedical_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Comprehend Medical examples using AWS CLI: infer-rx-norm (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehendmedical-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehendmedical-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehendmedical-code-examples-9.md
---

# Amazon Comprehend Medical examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehendmedical_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Comprehend Medical examples using AWS CLI: infer-rx-norm (cont. 2).

## infer-rx-norm (cont. 2)

For more information, see [Infer RxNorm](https://docs.aws.amazon.com/comprehend/latest/dg/ontology-linking-rxnorm.html) in the *Amazon Comprehend Medical Developer Guide*.
Example 2: To detect medication entities and link to RxNorm from a file path.
The following infer-rx-norm example shows and labels the detected medication entities and links those entities to concept identifiers (RxCUI) from the National Library of Medicine RxNorm database.

```
aws comprehendmedical infer-rx-norm \
    --text {{file://rxnorm.txt}}
```
Contents of rxnorm.txt:

```
{
    "Patient reports taking Levothyroxine 125 micrograms p.o. once daily, but denies taking Synthroid."
}
```
Output:
