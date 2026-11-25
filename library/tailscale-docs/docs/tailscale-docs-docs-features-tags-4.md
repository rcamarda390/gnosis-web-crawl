---
title: "Group devices with tags: Advanced tag hierarchies"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tags.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Group devices with tags: Advanced tag hierarchies."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tags.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tags-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tags-5.md
---

# Group devices with tags

> Source: https://tailscale.com/docs/features/tags.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Group devices with tags: Advanced tag hierarchies.

## Advanced tag hierarchies

Designating tag owners is flexible by design. You can assign as many tag owners as you need to a device, and these tag owners can be users, groups, or other tags. Because you can assign a tag as an owner of another tag, it's possible to create complex hierarchies of tag ownership. As a result, it's best practice to maintain clear documentation of how you use tags and to audit tags using tools such as [access control policy tests][docs-policy-syntax-tests].

## Best practices

To leverage tags effectively, consider the following best practices:

* Define clear naming conventions for tags. Ideally, tag names should follow a consistent and descriptive pattern throughout your tailnet. Defining and enforcing a naming convention early on reduces the likelihood of problems such as ambiguous tag names later on. For example, a tag named "foo-bar" doesn't tell you anything about what the tag is intended for, but a tag name "prod-postgresql-server" tells you that the tag is for PostgreSQL servers in a production environment. However, even with descriptive names, it's a good idea to document your organization's tag conventions.
* Use auth keys. By using [auth keys][docs-auth-keys] with pre-assigned tags, you can streamline the process of authenticating and approving tagged devices.
* Don't use tags to authenticate user-owned devices. Tags are intended to authenticate servers and devices that provide a service, which means they have qualities that make them unsuitable for end-user devices, such as a MacBook or an Android phone. Additionally, a device cannot simultaneously use tag-based and user-based identities. Adding a tag to a previously user-authenticated device removes the user's identity.
* Carefully consider each tag's owners. Tags are defined by their owners in the tagOwners section of the tailnet policy file. Because of their flexibility and the ability for a tag to own another tag, tags can take on [complex ownership hierarchies][ar-ownership-hierarchies].

## Common patterns for tag names

Tags let you reflect access patterns and network segments based on your organization's requirements. These access patterns and network segments usually fall into a few common categories. Use consistent patterns for tag names based on these categories to make your access control policies easier to understand and maintain over time. Some common categories of access to consider in your tag names are:

* Server role: for example, application server, database, or queue.
* Application name: for example, support console, finance reporting, or operations dashboard.
* Environment: for example, production, staging, or development
* Location: for example, Americas, EMEA, South Asia.

While a device can have many tags assigned to it, tags are not "joined" for access rules. For example, you cannot define a rule that permits access to devices with both tag:prod and tag:database. Instead, you can use a composite tag such as tag:prod-database to represent this type of segmented access pattern. Below are some examples of composite tags.

| Tag                             | Access control                                       |
| :---------------------------------- | :------------------------------------------------------- |
| tag:prod-app                      | To production application servers                        |
| tag:nonprod-db                    | To non-production database servers                       |
| tag:prod-app-finance-reporting    | To the production finance reporting application          |
| tag:prod-emea-app-support-console | To the production support console application in EMEA    |
| tag:prod-asiasouth-ingest-logging | To the production logging ingest endpoint in South Asia. |

## Working with tags

Use the following sections to find more information about working with tags:

* [Define a tag][ar-define-a-tag].
* [Define tag owners][ar-define-tag-owners].
* [Apply tags to a device][ar-apply-a-tag-to-a-device].
* [Apply a tag from another tag][ar-apply-a-tag-from-another-tag].
