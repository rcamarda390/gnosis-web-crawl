---
title: "GitLab advisory database"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/gitlab_advisory_database
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab advisory database."
relates_to:
  - by-subject/gitlab/user/gitlab-user-application-security-gitlab-advisory-database-2.md
---

# GitLab advisory database

> Source: https://docs.gitlab.com/user/application_security/gitlab_advisory_database · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab advisory database.

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

GitLab maintains two advisory feeds for software dependencies and synchronizes them to your GitLab instance:

- Vulnerability advisories, for packages with known vulnerabilities.
- Malware advisories, for packages that are malicious.

## GitLab advisories for vulnerabilities

The GitLab advisory database (GLAD) aggregates security advisories for software dependencies from public data feeds,
such as the [National Vulnerability Database](https://nvd.nist.gov/) (NVD) and [GitHub Security Advisories](https://github.com/advisories) (GHSA),
and from proprietary advisories.

Advisories identify vulnerabilities by their [CVE](by-subject/gitlab/user/gitlab-user-application-security-terminology.md) identifier.
When a vulnerability has no CVE identifier, advisories use another identifier, such as a GHSA ID.
Advisories also classify weaknesses with [CWE](by-subject/gitlab/user/gitlab-user-application-security-terminology.md) and rate impact with [CVSS](by-subject/gitlab/user/gitlab-user-application-security-terminology.md) scores.

> [!note]
> GitLab synchronizes GLAD to your instance automatically.
> In [offline environments](https://docs.gitlab.com/user/offline_deployments/_index.md), [download the advisory data on a machine with internet access](https://docs.gitlab.com/topics/offline/package-metadata-database.md#download-v2-package-metadata-with-gsutil) and copy it to the instance instead.

These features use GLAD advisories:

- [Dependency scanning using SBOM](https://docs.gitlab.com/user/dependency_scanning/dependency_scanning_sbom/_index.md) creates a vulnerability when a pipeline detects a vulnerable package.
- [Continuous vulnerability scanning](https://docs.gitlab.com/user/continuous_vulnerability_scanning/_index.md) creates a vulnerability when a new advisory affects a package, without a pipeline.

[Dependency scanning with Gemnasium](https://docs.gitlab.com/user/dependency_scanning/_index.md#dependency-scanning-with-gemnasium) uses the legacy GitLab advisory database instead.

### Supported package types for vulnerability advisories

GLAD covers components with these package types:
cargo, conan, go, maven, npm, nuget, packagist, pub, pypi, rubygem, and swift.

## GitLab advisories for malware

- [Introduced](https://gitlab.com/groups/gitlab-org/-/epics/20876) in GitLab 19.3 [with flags](https://docs.gitlab.com/administration/feature_flags/_index.md) named sync_malware_advisories and ingest_malware_advisories. Disabled by default.
- [Enabled on GitLab.com, GitLab Self-Managed, and GitLab Dedicated](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/249740) in GitLab 19.3.
- [Generally available](https://gitlab.com/groups/gitlab-org/-/epics/20876) in GitLab 19.5. Feature flags sync_malware_advisories and ingest_malware_advisories removed.

GitLab advisories for malware (GLAM) is a separate feed of advisories for malicious packages published to package registries.
GitLab builds GLAM from the [OpenSSF malicious-packages project](https://github.com/ossf/malicious-packages),
upstream feeds from package registries, and its own analysis of newly published packages.
Intentionally malicious packages do not qualify for CVE identifiers, so GLAM tracks them with its own IDs
in the format GLAM-<year>-<month>-<sequence>, for example GLAM-2026-09-00138.

> [!note]
> GitLab synchronizes GLAM to your instance automatically.
> In offline environments, [download the malware advisories on a machine with internet access](https://docs.gitlab.com/topics/offline/package-metadata-database.md#download-gitlab-v3-malware-advisories) and copy them to the instance instead.

These features use GLAM advisories:

- [Dependency scanning using SBOM](https://docs.gitlab.com/user/dependency_scanning/_index.md#dependency-scanning-using-sbom) creates a vulnerability when a pipeline detects a malicious package.
- [Continuous vulnerability scanning](https://docs.gitlab.com/user/continuous_vulnerability_scanning/_index.md#malicious-packages) creates a vulnerability without a pipeline.
- [Merge request approval policies](https://docs.gitlab.com/user/policies/merge_request_approval_policies.md#block-malicious-packages-with-the-malware-rule) block merge requests that introduce a malicious package.
