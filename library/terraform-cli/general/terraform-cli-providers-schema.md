---
title: "Command: terraform providers schema"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/providers/schema
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: terraform providers schema."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-providers-schema-2.md
---

# Command: terraform providers schema

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/providers/schema · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: terraform providers schema.

The terraform providers schema command is used to print detailed schemas for the providers used in the current configuration.

terraform providers schema requires Terraform v0.12 or later.

## Usage

Usage: terraform providers schema [options]

The following flags are available:

* -json - Displays the schemas in a machine-readable, JSON format.

Please note that, at this time, the -json flag is a *required* option. In future releases, this command will be extended to allow for additional options.

The output includes a format_version key, which as of Terraform 1.1.0 has
value "1.0". The semantics of this version are:

* We will increment the minor version, e.g. "1.1", for backward-compatible
  changes or additions. Ignore any object properties with unrecognized names to
  remain forward-compatible with future minor versions.
* We will increment the major version, e.g. "2.0", for changes that are not
  backward-compatible. Reject any input which reports an unsupported major
  version.

We will introduce new major versions only within the bounds of
the Terraform 1.0 Compatibility Promises.

## Format Summary

The following sections describe the JSON output format by example, using a pseudo-JSON notation.
Important elements are described with comments, which are prefixed with //.
To avoid excessive repetition, we've split the complete format into several discrete sub-objects, described under separate headers. References wrapped in angle brackets (like <block-representation>) are placeholders which, in the real output, would be replaced by an instance of the specified sub-object.

The JSON output format consists of the following objects and sub-objects:

* Providers Schema Representation - the top-level object returned by terraform providers schema -json
* Schema Representation - a sub-object of providers, resources, and data sources that describes their schema, along with function signatures
* Block Representation - a sub-object of schemas that describes attributes and nested blocks
* Function Representation - a sub-object of functions that describes parameters, the return, and additional documentation
* Parameter Representation - a sub-object of function signatures that describes their type and additional documentation

## Providers Schema Representation

```
{
  "format_version": "1.0",

  // "provider_schemas" describes the provider schemas for all
  // providers throughout the configuration tree.
  "provider_schemas": {
    // keys in this map are the provider type, such as "random"
    "example_provider_name": {
      // "provider" is the schema for the provider configuration
      "provider": <schema-representation>,

      // "resource_schemas" map the resource type name to the resource's schema
      "resource_schemas": {
        "example_resource_name": <schema-representation>
      },

      // "data_source_schemas" map the data source type name to the
      // data source's schema
      "data_source_schemas": {
        "example_datasource_name": <schema-representation>,
      },

      // "functions" map the provider function name to the function definition
      "functions": {
        "example_function": <function-representation>
      }
    },
    "example_provider_two": { … }
  }
}
```

## Schema Representation

A schema representation pairs a provider or resource schema (in a "block") with that schema's version.

```
{
  // "version" is the schema version, not the provider version
  "version": int64,
  "block": <block-representation>
}
```
