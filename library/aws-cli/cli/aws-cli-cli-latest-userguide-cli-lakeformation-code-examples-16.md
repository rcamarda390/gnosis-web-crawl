---
title: "Lake Formation examples using AWS CLI: search-databases-by-lf-tags"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lakeformation_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lake Formation examples using AWS CLI: search-databases-by-lf-tags."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lakeformation-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lakeformation-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lakeformation-code-examples-17.md
---

# Lake Formation examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lakeformation_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lake Formation examples using AWS CLI: search-databases-by-lf-tags.

## search-databases-by-lf-tags

<a name="lakeformation_SearchDatabasesByLfTags_cli_topic"></a>

The following code example shows how to use search-databases-by-lf-tags.

AWS CLI
To search on database resources by LFTags
The following search-databases-by-lf-tags example search on database resources matching LFTag expression.

```
aws lakeformation search-databases-by-lf-tags \
    --cli-input-json {{file://input.json}}
```
Contents of input.json:

```
{
    "MaxResults": 1,
    "CatalogId": "123456789111",
    "Expression": [{
        "TagKey": "usergroup",
        "TagValues": [
            "developer"
        ]
    }]
}
```
Output:

```
{
    "DatabaseList": [{
        "Database": {
            "CatalogId": "123456789111",
            "Name": "tpc"
        },
        "LFTags": [{
            "CatalogId": "123456789111",
            "TagKey": "usergroup",
            "TagValues": [
                "developer"
            ]
        }]
    }]
}
```
For more information, see [Viewing the resources that a LF-Tag is assigned to](https://docs.aws.amazon.com/lake-formation/latest/dg/TBAC-view-tag-resources.html) in the *AWS Lake Formation Developer Guide*.
+  For API details, see [SearchDatabasesByLfTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lakeformation/search-databases-by-lf-tags.html) in *AWS CLI Command Reference*.

## search-tables-by-lf-tags

<a name="lakeformation_SearchTablesByLfTags_cli_topic"></a>

The following code example shows how to use search-tables-by-lf-tags.

AWS CLI
To search on table resources by LFTags
The following search-tables-by-lf-tags example search on table resources matching LFTag expression.

```
aws lakeformation search-tables-by-lf-tags \
    --cli-input-json {{file://input.json}}
```
Contents of input.json:

```
{
    "MaxResults": 2,
    "CatalogId": "123456789111",
    "Expression": [{
        "TagKey": "usergroup",
        "TagValues": [
            "developer"
        ]
    }]
}
```
Output:
