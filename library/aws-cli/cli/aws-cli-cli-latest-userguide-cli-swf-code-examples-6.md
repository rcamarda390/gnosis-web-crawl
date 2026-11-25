---
title: "Amazon SWF examples using AWS CLI: list-workflow-types"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_swf_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SWF examples using AWS CLI: list-workflow-types."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-swf-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-swf-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-swf-code-examples-7.md
---

# Amazon SWF examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_swf_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SWF examples using AWS CLI: list-workflow-types.

## list-workflow-types

<a name="swf_ListWorkflowTypes_cli_topic"></a>

The following code example shows how to use list-workflow-types.

AWS CLI
To list workflow types
The following list-workflow-types example gets a list of the workflow types for a domain. The --domain and --registration-status arguments are required.

```
aws swf list-workflow-types \
    --domain {{DataFrobtzz}} \
    --registration-status {{REGISTERED}}
```
Output:

```
{
    "typeInfos": [
        {
            "status": "REGISTERED",
            "creationDate": 1371454149.598,
            "description": "DataFrobtzz subscribe workflow",
            "workflowType": {
                "version": "v3",
                "name": "subscribe"
            }
        }
    ]
}
```
As with list-activity-types, you can use the --name argument to select only workflow types with a particular name, and use the --maximum-page-size argument in coordination with --next-page-token to page results. To reverse the order in which results are returned, use --reverse-order.
For more information, see [Basic workflow concepts in Amazon SWF](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dg-basic.html) in the *Amazon Simple Workflow Service Developer Guide*.
+  For API details, see [ListWorkflowTypes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/swf/list-workflow-types.html) in *AWS CLI Command Reference*.

## register-domain

<a name="swf_RegisterDomain_cli_topic"></a>

The following code example shows how to use register-domain.

AWS CLI
To register a domain
The following register-domain example registers a new domain. There are two required parameters, --name, which takes the domain name, and --workflow-execution-retention-period-in-days, which takes an integer to specify the number of days to retain workflow execution data on this domain, up to a maximum period of 90 days (for more information, see the SWF FAQ <https://aws.amazon.com/swf/faqs/\#retain\_limit>). Workflow execution data will not be retained after the specified number of days have passed.

```
aws swf register-domain \
    --name {{MyNeatNewDomain}} \
    --workflow-execution-retention-period-in-days {{0}}
```
This command produces no output.
When you register a domain, nothing is returned, but you can use swf list-domains or swf describe-domain to see the new domain.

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
            "name": "MyNeatNewDomain"
        },
        {
            "status": "REGISTERED",
            "name": "erontest"
        }
    ]
}
```
The following example uses swf describe-domain to see the new domain.

```
aws swf describe-domain \
    --name {{MyNeatNewDomain}}
```
Output:

## register-domain (cont. 1)

```
{
    "domainInfo": {
        "status": "REGISTERED",
        "name": "MyNeatNewDomain"
    },
    "configuration": {
        "workflowExecutionRetentionPeriodInDays": "0"
    }
}
```
For more information, see [Domains in Amazon SWF](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-domains.html) in the *Amazon Simple Workflow Service Developer Guide*.
+  For API details, see [RegisterDomain](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/swf/register-domain.html) in *AWS CLI Command Reference*.
