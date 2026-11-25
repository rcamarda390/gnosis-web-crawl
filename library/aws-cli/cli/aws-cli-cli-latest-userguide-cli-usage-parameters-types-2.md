---
title: "Common parameter types in the AWS CLI: Blob"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-types.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Common parameter types in the AWS CLI: Blob."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-types.md
---

# Common parameter types in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-types.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Common parameter types in the AWS CLI: Blob.

## Blob

<a name="parameter-type-blob"></a>

To pass a value to a parameter with type blob, you must specify a path to a local file that contains the binary data using the fileb:// prefix. Files referenced using the fileb:// prefix are always treated as raw unencoded binary. The specified path is interpreted as being relative to the current working directory. For example, the --plaintext parameter for aws kms encrypt is a blob.

```
$ aws kms encrypt \
    --key-id 1234abcd-12ab-34cd-56ef-1234567890ab \
    {{--plaintext fileb://ExamplePlaintextFile}} \
    --output text \
    --query CiphertextBlob | base64 \
    --decode > ExampleEncryptedFile
```

Note
For backwards compatibility, you can use the file:// prefix. There are two formats used based on the file setting cli\_binary\_format or --cli-binary-format command line option:
Default for the AWS CLI version 2. If the setting's value is base64, files referenced using the file:// prefix are treated as base64-encoded text.
Default for the AWS CLI version 1. If the setting's value is raw-in-base64-out, files referenced using the file:// prefix is read as text and then the AWS CLI attempts to encode it to binary.
For more information, see the file setting cli\_binary\_format or --cli-binary-format command line option.

## Streaming blob

<a name="parameter-type-streaming-blob"></a>

Streaming blobs such as aws cloudsearchdomain upload-documents do not use prefixes. Instead, streaming blob parameters are formatted using the direct file path. The following example uses the direct file path document-batch.json for the aws cloudsearchdomain upload-documents command:

```
$ aws cloudsearchdomain upload-documents \
    --endpoint-url https://doc-my-domain.us-west-1.cloudsearch.amazonaws.com \
    --content-type application/json \
    --documents {{document-batch.json}}
```

## Map

<a name="parameter-type-map"></a>

A set of key-value pairs specified in JSON or by using the CLI's [shorthand syntax](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-shorthand.md). The following JSON example reads an item from an Amazon DynamoDB table named *my-table* with a map parameter, --key. The parameter specifies the primary key named *id* with a number value of *1* in a nested JSON structure.

For more advanced JSON usage in a command line, consider using a command line JSON processor, like jq, to create JSON strings. For more information on jq, see the [jq repository](http://stedolan.github.io/jq/) on *GitHub*.

```
$ aws dynamodb get-item --table-name my-table --key '{"id": {"N":"1"}}'

{
    "Item": {
        "name": {
            "S": "John"
        },
        "id": {
            "N": "1"
        }
    }
}
```

## Document

<a name="parameter-type-document"></a>

Note
[Shorthand syntax](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-shorthand.md) is not compatible with document types.

Document types are used to send data without needing to embed JSON inside strings. The document type enables services to provide arbitrary schemas for you to use more flexible data types.

This allows for sending JSON data without needing to escape values. For example, instead of using the following escaped JSON input:

```
{"document": "{\"key\":true}"}
```

You can use the following document type:

```
{"document": {"key": true}}
```

### Valid values for document types
<a name="parameter-type-document-valid"></a>

Due to the flexible nature of document types, there are multiple valid value types. Valid values include the following:

String

```
--option {{'"value"'}}
```

Number

```
--option {{123}}
--option {{123.456}}
```

Boolean

```
--option {{true}}
```

Null

```
--option {{null}}
```

Array

```
--option {{'["value1", "value2", "value3"]'}}
--option {{'["value", 1, true, null, ["key1", 2.34], {"key2": "value2"}]'}}
```

Object

```
--option {{'{"key": "value"}'}}
--option {{'{"key1": "value1", "key2": 123, "key3": true, "key4": null, "key5": ["value3", "value4"], "key6": {"value5": "value6"}'}}
```
