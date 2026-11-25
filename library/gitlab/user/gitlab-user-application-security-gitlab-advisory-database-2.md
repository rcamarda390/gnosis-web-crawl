---
title: "GitLab advisory database: Supported package types for malware advisories"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/gitlab_advisory_database
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab advisory database: Supported package types for malware advisories."
relates_to:
  - by-subject/gitlab/user/gitlab-user-application-security-gitlab-advisory-database.md
---

# GitLab advisory database

> Source: https://docs.gitlab.com/user/application_security/gitlab_advisory_database · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab advisory database: Supported package types for malware advisories.

## Supported package types for malware advisories

GLAM covers components with these package types:
cargo, go, maven, npm, nuget, pypi, and rubygem.
Components with other package types, such as conan or container scanning types like deb, are never flagged as malicious.

## Legacy GitLab advisory database

Dependency scanning with Gemnasium uses the legacy GitLab advisory database, a subset of GLAD
without the proprietary advisories added from September 29, 2026.
To browse it, go to [advisories.gitlab.com](https://advisories.gitlab.com).

## Look up advisories with the GraphQL API

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed
- Status: Experiment

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/503307) in GitLab 18.11 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named pm_advisory_graphql. Disabled by default. This feature is an [experiment](https://docs.gitlab.com/policy/development_stages_support.md).

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.
> This feature is available for testing, but not ready for production use.

To check which advisories your GitLab instance has, look them up by identifier:

- [Query.packageMetadataAdvisory to look up a single advisory](https://docs.gitlab.com/api/graphql/reference/queries.md#packagemetadataadvisory)
- [Query.packageMetadataAdvisories to look up multiple advisories](https://docs.gitlab.com/api/graphql/reference/queries.md#packagemetadataadvisories)

Results include proprietary and container scanning advisories, but not malware advisories.
When several advisories share an identifier, only Query.packageMetadataAdvisories returns all of them.

## Single advisory

To look up a single advisory by identifier:

```graphql
{
  packageMetadataAdvisory(identifier: "CVE-2026-34598") {
    id
    title
    description
    publishedDate
    identifiers {
      name
      url
    }
  }
}
```

Example response:

```json
{
  "data": {
    "packageMetadataAdvisory": {
      "id": "gid://gitlab/PackageMetadata::Advisory/8295281",
      "title": "YesWiki has Persistent Blind XSS at \"/?BazaR&vue=consulter\"",
      "description": "A stored and blind XSS vulnerability exists in the form title field. A malicious attacker can inject JavaScript without any authentication via a form title that is saved in the backend database. When any user visits that injected page, the JavaScript payload gets executed.\n\nType: Stored and Blind Cross-Site Scripting (XSS)\nAffected Component: form title input field\nAuthentication Required: No (Unauthenticated attack possible)\nImpact: Arbitrary JavaScript execution in victim's browser",
      "publishedDate": "2026-04-01",
      "identifiers": [
        {
          "name": "CVE-2026-34598",
          "url": "https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-34598"
        },
        {
          "name": "GHSA-37fq-47qj-6j5j",
          "url": "https://github.com/advisories/GHSA-37fq-47qj-6j5j"
        }
      ]
    }
  },
  "correlationId": "9f10f45bdb871a6e-MEL"
}
```

## Multiple advisories

To look up multiple advisories by identifiers:

```graphql
{
  packageMetadataAdvisories(identifiers: ["CVE-2026-34598", "CVE-2026-34601"]) {
    nodes {
      id
      title
      description
      publishedDate
      identifiers {
        name
        url
      }
    }
  }
}
```

The response has the same fields as the single advisory response, with one entry in nodes for each matching advisory.

## Null responses

Both endpoints return null instead of an error when any of these conditions is true:

- The request is not authenticated.
- The pm_advisory_graphql feature flag is not enabled for your user.
- Your GitLab instance does not have an Ultimate license.

For example:

```json
{
  "data": {
    "packageMetadataAdvisory": null
  }
}
```

Query.packageMetadataAdvisory also returns null when no advisory matches the identifier.
To confirm that the API is available, look up an identifier that you know exists, such as CVE-2026-34598.
