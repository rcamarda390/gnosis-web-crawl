---
title: "Support examples using AWS CLI: refresh-trusted-advisor-check"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_support_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Support examples using AWS CLI: refresh-trusted-advisor-check."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-support-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-support-code-examples-5.md
---

# Support examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_support_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Support examples using AWS CLI: refresh-trusted-advisor-check.

## refresh-trusted-advisor-check

<a name="support_RefreshTrustedAdvisorCheck_cli_topic"></a>

The following code example shows how to use refresh-trusted-advisor-check.

AWS CLI
To refresh an AWS Trusted Advisor check
The following refresh-trusted-advisor-check example refreshes the Amazon S3 Bucket Permissions Trusted Advisor check in your AWS account.

```
aws support refresh-trusted-advisor-check \
    --check-id {{"Pfx0RwqBli"}}
```
Output:

```
{
    "status": {
        "checkId": "Pfx0RwqBli",
        "status": "enqueued",
        "millisUntilNextRefreshable": 3599992
    }
}
```
For more information, see [AWS Trusted Advisor](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html) in the *AWS Support User Guide*.
+  For API details, see [RefreshTrustedAdvisorCheck](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/support/refresh-trusted-advisor-check.html) in *AWS CLI Command Reference*.

## resolve-case

<a name="support_ResolveCase_cli_topic"></a>

The following code example shows how to use resolve-case.

AWS CLI
To resolve a support case
The following resolve-case example resolves a support case in your AWS account.

```
aws support resolve-case \
    --case-id {{"case-12345678910-2013-c4c1d2bf33c5cf47"}}
```
Output:

```
{
    "finalCaseStatus": "resolved",
    "initialCaseStatus": "work-in-progress"
}
```
For more information, see [Case management](https://docs.aws.amazon.com/awssupport/latest/user/case-management.html) in the *AWS Support User Guide*.
+  For API details, see [ResolveCase](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/support/resolve-case.html) in *AWS CLI Command Reference*.
