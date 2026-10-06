---
title: "Security glossary: Primary identifier"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/terminology
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Security glossary: Primary identifier."
relates_to: ["gitlab-user-application-security-terminology", "gitlab-user-application-security-terminology-3", "gitlab-user-application-security-terminology-5"]
---

# Security glossary

> Source: https://docs.gitlab.com/user/application_security/terminology · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Security glossary: Primary identifier.

## Primary identifier

The first [identifier](#identifier) is the primary identifier. The primary identifier must be stable.
Subsequent scans must return the same value for the same finding, even if the location of the vulnerability has changed.

## Processor

Software that accepts an input and transforms it according to specified criteria, either by modifying the input data or by attaching additional metadata as an output. Processors exist to support scanner operations and are commonly used in pre-scan and post-scan phases. Unlike [filters](#pre-filter), processors do not have decision-making capabilities to control workflow continuation or termination based on business logic. Instead, they perform transformations and pass the results forward unconditionally.

### Pre-processor

Pre-processors typically perform data preparation tasks such as normalizing input formats, enriching scan targets with additional context, applying target-specific transformations, or augmenting configuration parameters. They ensure that the scanner receives properly formatted and enhanced inputs optimized for the scanning operation.

### Post-processor

Post-processors apply intelligent analysis to scan results after the [scanner](#scanner) completes its operation. Post-processors enhance raw scanner output through operations like vulnerability classification, false positive filtering, severity adjustment, and contextual enrichment. Scanner results can pass through multiple post-processors in sequence before the processed results are returned to the [analyzer](#analyzer).

## Reachability

Reachability indicates whether a [component](#component) listed as a dependency in a project is actually used in the codebase.

## Report finding

A [finding](#finding) that only exists in a report produced by an analyzer, and is yet to be
persisted to the database. The report finding becomes a [vulnerability finding](#vulnerability-finding)
after it's imported into the database.

## Scan type (report type)

Describes the type of scan. This must be one of the following:

- `api_fuzzing`
- `container_scanning`
- `coverage_fuzzing`
- `dast`
- `dependency_scanning`
- `sast`
- `secret_detection`

This list is subject to change as scanners are added.

## Scan target type

A discrete unit of content or artifact that serves as the scope boundary for running the scan. Each scan target type represents a self-contained entity with defined scanning constraints. A specific instance of a scan target type (such as a particular Git repository or container image) is referred to as a "scan target". Examples of scan target types include Git repositories, file systems, containers, and so on.

## Scanner

Software that scans for security vulnerabilities in a scan target (an instance of a [scan target type](#scan-target-type)). It is generally a stateless component that receives necessary scan configuration parameters and scan payloads from the analyzer. The resulting scan report is not necessarily in the [Secure report format](#secure-report-format). A scanner can be a sophisticated component that wraps one or more scan engines with additional processors (for example, the secret detection scanner), or it can be as simple as a standalone scan engine (for example, Trivy).

## Secure product

A group of features related to a specific area of application security with first-class support by
GitLab.

Products include container scanning, dependency scanning, dynamic application security
testing (DAST), secret detection, static application security testing (SAST), and fuzz testing.

Each of these products typically includes one or more analyzers.

## Secure report format

A standard report format that Secure products comply with when creating JSON reports. The format is described by a
[JSON schema](https://gitlab.com/gitlab-org/security-products/security-report-schemas).

## Security dashboard

Provides an overview of all the vulnerabilities for a project, group, or GitLab instance.
Vulnerabilities are only created from findings discovered on the project's default branch.
