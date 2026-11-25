---
title: "create-landing-zone"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/create-landing-zone.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use create-landing-zone."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-create-landing-zone-2.md
---

# create-landing-zone

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/create-landing-zone.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use create-landing-zone.

## Description

Creates a new landing zone. This API call starts an asynchronous operation that creates and configures a landing zone, based on the parameters specified in the manifest JSON file.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/controltower-2018-05-10/CreateLandingZone)

create-landing-zone uses document type values. Document types follow the JSON data model where valid values are: strings, numbers, booleans, null, arrays, and objects. For command input, options and nested parameters that are labeled with the type document must be provided as JSON. Shorthand syntax does not support document types.

## Synopsis

```
  create-landing-zone
[--remediation-types <value>]
[--tags <value>]
[--manifest <value>]
--landing-zone-version <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]

```

## Options

--remediation-types (list)

Specifies the types of remediation actions to apply when creating the landing zone, such as automatic drift correction or compliance enforcement.

Constraints:
- min: 1
- max: 1

(string)

Possible values:
- INHERITANCE_DRIFT

Syntax:

```
"string" "string" ...

```

--tags (map)

Tags to be applied to the landing zone.

Constraints:
- min: 0
- max: 200

key -> (string)

Constraints:
- min: 1
- max: 128

value -> (string)

Constraints:
- min: 0
- max: 256

Shorthand Syntax:

```
KeyName1=string,KeyName2=string

```

JSON Syntax:

```
{"string": "string"
  ...}

```

--manifest (document)

The manifest JSON file is a text file that describes your Amazon Web Services resources. For examples, review [Launch your landing zone](https://docs.aws.amazon.com/controltower/latest/userguide/lz-api-launch) .

JSON Syntax:

```
{...}

```

--landing-zone-version (string) [required]

The landing zone version, for example, 3.0.

Constraints:
- min: 3
- max: 10
- pattern: \d+.\d+

--cli-input-json | --cli-input-yaml (string) Reads arguments from the JSON string provided. The JSON string follows the format provided by --generate-cli-skeleton. If other arguments are provided on the command line, those values will override the JSON-provided values. It is not possible to pass arbitrary binary values using a JSON-provided value as the string will be taken literally. This may not be specified along with --cli-input-yaml.

## Options (cont. 1)

--generate-cli-skeleton (string) Prints a JSON skeleton to standard output without sending an API request. If provided with no value or the value input, prints a sample input JSON that can be used as an argument for --cli-input-json. Similarly, if provided yaml-input it will print a sample input YAML that can be used with --cli-input-yaml. If provided with the value output, it validates the command inputs and returns a sample output JSON for that command. The generated JSON skeleton is not stable between versions of the AWS CLI and there are no backwards compatibility guarantees in the JSON skeleton generated.
