---
title: "Amazon SWF examples using AWS CLI: list-domains"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_swf_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SWF examples using AWS CLI: list-domains."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-swf-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-swf-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-swf-code-examples-6.md
---

# Amazon SWF examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_swf_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SWF examples using AWS CLI: list-domains.

## list-domains

<a name="swf_ListDomains_cli_topic"></a>

The following code example shows how to use list-domains.

AWS CLI
Example 1: To list your registered domains
The following list-domains example lists the REGISTERED SWF domains that you have registered for your account.

```
aws swf list-domains \
    --registration-status {{REGISTERED}}
```
Output:

```
{
    "domainInfos": [
        {
            "status": "REGISTERED",
            "name": "DataFrobotz"
        },
        {
            "status": "REGISTERED",
            "name": "erontest"
        }
    ]
}
```
For more information, see [Domains in Amazon SWF](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-domains.html) in the *Amazon Simple Workflow Service Developer Guide*.
Example 2: To list your deprecated domains
The following list-domains example lists the DEPRECATED SWF domains that you have registered for your account. Deprecated domains are domains that can not register new workflows or activities, but that can still be queried.

```
aws swf list-domains \
    --registration-status {{DEPRECATED}}
```
Output:

```
{
    "domainInfos": [
        {
            "status": "DEPRECATED",
            "name": "MyNeatNewDomain"
        }
    ]
}
```
For more information, see [Domains in Amazon SWF](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-domains.html) in the *Amazon Simple Workflow Service Developer Guide*.
Example 3: To list the first page of registered domains
The following list-domains example lists the first page REGISTERED SWF domains that you have registered for your account using the --maximum-page-size option.

```
aws swf list-domains \
    --registration-status {{REGISTERED}} \
    --maximum-page-size {{1}}
```
Output:

## list-domains (cont. 1)

```
{
    "domainInfos": [
        {
            "status": "REGISTERED",
            "name": "DataFrobotz"
        }
    ],
    "nextPageToken": "AAAAKgAAAAEAAAAAAAAAA2QJKNtidVgd49TTeNwYcpD+QKT2ynuEbibcQWe2QKrslMGe63gpS0MgZGpcpoKttL4OCXRFn98Xif557it+wSZUsvUDtImjDLvguyuyyFdIZtvIxIKEOPm3k2r4OjAGaFsGOuVbrKljvla7wdU7FYH3OlkNCP8b7PBj9SBkUyGoiAghET74P93AuVIIkdKGtQ=="
}
```
For more information, see [Domains in Amazon SWF](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-domains.html) in the *Amazon Simple Workflow Service Developer Guide*.
Example 4: To list the specified single page of registered domains
The following list-domains example lists the first page REGISTERED SWF domains that you have registered for your account using the --maximum-page-size option.
When you make the call again, this time supplying the value of nextPageToken in the --next-page-token argument, you'll get another page of results.

```
aws swf list-domains \
    --registration-status {{REGISTERED}} \
    --maximum-page-size {{1}} \
    --next-page-token {{"AAAAKgAAAAEAAAAAAAAAA2QJKNtidVgd49TTeNwYcpD+QKT2ynuEbibcQWe2QKrslMGe63gpS0MgZGpcpoKttL4OCXRFn98Xif557it+wSZUsvUDtImjDLvguyuyyFdIZtvIxIKEOPm3k2r4OjAGaFsGOuVbrKljvla7wdU7FYH3OlkNCP8b7PBj9SBkUyGoiAghET74P93AuVIIkdKGtQ=="}}
```
Output:

```
{
    "domainInfos": [
        {
            "status": "REGISTERED",
            "name": "erontest"
        }
    ]
}
```
When there are no further pages of results to retrieve, nextPageToken will not be returned in the results.
For more information, see [Domains in Amazon SWF](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-domains.html) in the *Amazon Simple Workflow Service Developer Guide*.
+  For API details, see [ListDomains](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/swf/list-domains.html) in *AWS CLI Command Reference*.
