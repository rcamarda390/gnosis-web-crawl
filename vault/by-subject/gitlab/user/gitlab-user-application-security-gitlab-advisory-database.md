---
title: "GitLab advisory database"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/gitlab_advisory_database
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab advisory database."
relates_to: ["gitlab-user-application-security-gitlab-advisory-database-2"]
---

# GitLab advisory database

> Source: https://docs.gitlab.com/user/application_security/gitlab_advisory_database · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab advisory database.

The [GitLab advisory database](https://gitlab.com/gitlab-org/security-products/gemnasium-db) (GLAD) serves as a repository for security advisories related to software dependencies. It is updated on an hourly basis with the latest security advisories.

The database is an essential component of both [dependency scanning](../dependency_scanning/_index.md) and [container scanning](../container_scanning/_index.md).

A free and open-source version of the GitLab advisory database is also available as [GitLab advisory database (open source edition)](https://gitlab.com/gitlab-org/advisories-community). The open source edition receives the same updates but with a 30-day delay.

## GitLab malware advisories

{{< details >}}

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated
- Status: Beta

{{< /details >}}

{{< history >}}

- [Introduced](https://gitlab.com/groups/gitlab-org/-/epics/20876) in GitLab 19.3 [with flags](../../../administration/feature_flags/_index.md) named `sync_malware_advisories` and `ingest_malware_advisories`. Disabled by default.
- [Enabled on GitLab.com, GitLab Self-Managed, and GitLab Dedicated](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/249740) in GitLab 19.3.

{{< /history >}}

> [!flag]
> The availability of this feature is controlled by a feature flag. For more information, see the history.

GitLab maintains a private database of advisories for known malicious packages found in package registries.
GitLab malware advisories (GLAM) are separate from the GLAD advisories described elsewhere on this page.
GitLab automatically synchronizes these advisories to your GitLab instance in the background.

GitLab obtains these advisories from three sources:

- The [OpenSSF malicious-packages project](https://github.com/ossf/malicious-packages), an open
  source repository of reports of malicious packages.
- Scans of public package registries run by GitLab.
- Upstream feeds of advisory data from package registries.

Each malware advisory has an ID that starts with `GLAM-`, in the form
`GLAM-<year>-<month>-<sequence>`, for example `GLAM-2026-09-00138`. Vulnerabilities created from
these advisories carry that ID as an identifier, and have no CVE identifier.

> [!note]
> In [offline environments](../offline_deployments/_index.md), GitLab cannot synchronize these advisories automatically.
> Instead, you [download them on a machine with internet access](../../../topics/offline/quick_start_guide.md#download-gitlab-v3-malware-advisories) and copy them to the instance.

These advisories serve three purposes:

## GitLab malware advisories (cont. 1)

- [Dependency scanning](../dependency_scanning/_index.md#dependency-scanning-using-sbom) uses them to create a vulnerability when a pipeline detects a malicious package.
- [Continuous vulnerability scanning](../continuous_vulnerability_scanning/_index.md#malicious-packages)
  uses them to create a vulnerability without requiring a pipeline to run.
- [Merge request approval policies](../policies/merge_request_approval_policies.md#block-malicious-packages-with-the-malware-rule)
  use them to block a merge request that introduces a malicious package.

## Supported package types

Malware advisories are available for components with the following
[PURL types](https://github.com/package-url/purl-spec/blob/346589846130317464b677bc4eab30bf5040183a/PURL-TYPES.rst):

- `cargo`
- `go`
- `maven`
- `npm`
- `nuget`
- `pypi`
- `rubygem`

This is a subset of the PURL types supported for
[regular advisories](../dependency_scanning/continuous_dependency_scanning/_index.md#supported-package-types).
There are no malware advisories for `conan`, `packagist`, `pub`, or `swift`, so components with
those PURL types are never flagged as malicious. There are also no malware advisories for container
scanning PURL types, such as `apk` and `deb`.

## Standardization

GitLab advisories use standardized practices to communicate vulnerabilities and their
impact.

- [CVE](../terminology/_index.md#cve)
- [CVSS](../terminology/_index.md#cvss)
- [CWE](../terminology/_index.md#cwe)
