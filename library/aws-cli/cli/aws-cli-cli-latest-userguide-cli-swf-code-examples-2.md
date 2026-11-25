---
title: "Amazon SWF examples using AWS CLI: deprecate-domain"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_swf_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SWF examples using AWS CLI: deprecate-domain."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-swf-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-swf-code-examples-3.md
---

# Amazon SWF examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_swf_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SWF examples using AWS CLI: deprecate-domain.

## deprecate-domain

<a name="swf_DeprecateDomain_cli_topic"></a>

The following code example shows how to use deprecate-domain.

AWS CLI
To deprecate a domain
The following deprecate-domain example deprecates a domain. You can still see a deprecated domain, but cannot create new workflow executions or register types on it. The command has a sole required parameter, --name, which takes the name of the domain to deprecate.

```
aws swf deprecate-domain \
    --name {{MyNeatNewDomain}}
```
This command produces no output.
As with register-domain, no output is returned. If you use list-domains to view the registered domains, however, you will see that the domain has been deprecated and no longer appears in the returned data.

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
If you use --registration-status DEPRECATED with list-domains, you will see your deprecated domain.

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
You can still use describe-domain to get information about a deprecated domain.

```
aws swf describe-domain \
    --name {{MyNeatNewDomain}}
```
Output:

## deprecate-domain (cont. 1)

```
{
    "domainInfo": {
        "status": "DEPRECATED",
        "name": "MyNeatNewDomain"
    },
    "configuration": {
        "workflowExecutionRetentionPeriodInDays": "0"
    }
}
```
For more information, see [Domains in Amazon SWF](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-domains.html) in the *Amazon Simple Workflow Service Developer Guide*.
+  For API details, see [DeprecateDomain](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/swf/deprecate-domain.html) in *AWS CLI Command Reference*.

## describe-domain

<a name="swf_DescribeDomain_cli_topic"></a>

The following code example shows how to use describe-domain.

AWS CLI
To get information about a domain
The following describe-domain example gets detailed information about a particular domain. There is one required parameter: --name, which takes the name of the domain you want information about.

```
aws swf describe-domain \
    --name {{DataFrobotz}}
```
Output:

```
{
    "domainInfo": {
        "status": "REGISTERED",
        "name": "DataFrobotz"
    },
    "configuration": {
        "workflowExecutionRetentionPeriodInDays": "1"
    }
}
```
You can also use describe-domain to get information about deprecated domains.

```
aws swf describe-domain \
    --name {{MyNeatNewDomain}}
```
Output:

```
{
    "domainInfo": {
        "status": "DEPRECATED",
        "name": "MyNeatNewDomain"
    },
    "configuration": {
        "workflowExecutionRetentionPeriodInDays": "0"
    }
}
```
For more information, see [Domains in Amazon SWF](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-domains.html) in the *Amazon Simple Workflow Service Developer Guide*.
+  For API details, see [DescribeDomain](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/swf/describe-domain.html) in *AWS CLI Command Reference*.

## list-activity-types

<a name="swf_ListActivityTypes_cli_topic"></a>

The following code example shows how to use list-activity-types.

AWS CLI
To list activity types
The following list-activity-types example gets a list of the activity types for a domain. The --domain and --registration-status arguments are required.

```
aws swf list-activity-types \
    --domain {{DataFrobtzz}} \
    --registration-status {{REGISTERED}}
```
Output:
