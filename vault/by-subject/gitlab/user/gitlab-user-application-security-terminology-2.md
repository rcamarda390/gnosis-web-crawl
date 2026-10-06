---
title: "Security glossary: Dependency version conflict"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/terminology
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Security glossary: Dependency version conflict."
relates_to: ["gitlab-user-application-security-terminology", "gitlab-user-application-security-terminology-3"]
---

# Security glossary

> Source: https://docs.gitlab.com/user/application_security/terminology · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Security glossary: Dependency version conflict.

## Dependency version conflict

A dependency version conflict occurs when dependency version constraints cannot be satisfied.

Consider the following:

- Dependency X requires `packageA` at exactly version 1.0.0
- Dependency Y requires `packageA` version 1.0.1 or higher

In this example, no version of `packageA` can satisfy both constraints, resulting in a dependency
version conflict.

## Dependency version incompatibility

A dependency version incompatibility occurs when a package's version does not satisfy a version constraint.

Consider the following:

- `packageA` has versions `1.0.0` and `1.0.1`
- Dependency X requires `packageA` version 1.0.1 or higher

In this example, `packageA` version `1.0.0` does not satisfy the version constraint, and so is incompatible.
However, `packageA` version `1.0.1` does satisfy the constraint.

## Duplicate finding

A legitimate finding that is reported multiple times. This can occur when different scanners
discover the same finding, or when a single scan inadvertently reports the same finding more than
once.

## False positive

A finding that doesn't exist but is incorrectly reported as existing.

## Finding

An asset that has the potential to be vulnerable, identified in a project by an analyzer. Assets
include but are not restricted to source code, binary packages, containers, dependencies, networks,
applications, and infrastructure.

Findings are all potential vulnerability items scanners identify in MRs/feature branches. Only after merging to default does a finding become a [vulnerability](#vulnerability).

You can interact with vulnerability findings in two ways.

1. You can open an issue or merge request for the vulnerability finding.
1. You can dismiss the vulnerability finding. Dismissing the finding hides it from the default views.

## Grouping

A flexible and non-destructive way to visually organize vulnerabilities in groups when there are multiple findings
that are likely related but do not qualify for deduplication. For example, you can include findings that should be
evaluated together, would be fixed by the same action, or come from the same source.

## Identifier

An identifier is an ID for the vulnerability from an external database, such as Common Vulnerabilities and Exposures (CVE)
or Common Weakness Enumeration (CWE). A vulnerability may have multiple identifiers.
An identifier is composed of a type (like `CVE`) and an ID (like `CVE-2021-44228`).

## Insignificant finding

A legitimate finding that a particular customer doesn't care about.

## Known affected component

A component that matches the requirements for a vulnerability to be exploitable. For example,
`packageA@1.0.3` matches the name, package type, and one of the affected versions or version
ranges of `FAKECVE-2023-0001`.

## Location fingerprint

A finding's location fingerprint is a text value that's unique for each location on the attack
surface. Each security product defines this according to its type of attack surface. For example, SAST
incorporates file path and line number.

## Lockfile

A file that lists the direct and indirect dependencies of an application and their version numbers.
Its purpose is reproducibility, to ensure anyone installing the application's dependencies gets the
exact same versions. Some lock files, like `Gemfile.lock`, also include
dependency relationship information, but this is not a requirement.

Related term: [dependency graph export](#dependency-graph-export).

## Package managers

A package manager is a system that manages your project dependencies.

The package manager provides a method to install new dependencies (also referred to as "packages"), manage where packages are stored on your file system, and offer capabilities for you to publish your own packages.
