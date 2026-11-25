---
title: "Grants vs. ACLs: Grants"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/grants-vs-acls.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Grants vs. ACLs: Grants."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-grants-vs-acls.md
---

# Grants vs. ACLs

> Source: https://tailscale.com/docs/reference/grants-vs-acls.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Grants vs. ACLs: Grants.

## Grants

Grants represent an important evolution in Tailscale's access control capabilities, combining both network and application layer security into a unified, flexible [syntax][docs-grants-syntax]. Grants expand the security model from only controlling which devices can talk to each other to controlling what specific [capabilities][docs-grants-app-capabilities] devices and users can exercise when interacting with applications and services.

This evolution stems from recognizing a common pattern: both network permissions and application permissions essentially boil down to the same conceptual model: *a source has capabilities when communicating with a destination*. Grants formalize this concept, creating a concise, powerful way to define permissions. The grants system maintains the deny-by-default security model but removes redundant elements like the mandatory action field, as each grant inherently implies an accept action.

Grants also introduce more advanced access control parameters, including managing access to application features and controlling how a source accesses a destination (using [via][docs-via]).

For more information, refer to the [grants syntax reference][docs-grants-syntax].

## When to use each method

This section provides guidance on which access control method is most appropriate for different scenarios, explaining why grants are typically the preferred choice for new deployments while acknowledging the specific circumstances where ACLs might still be relevant. Understanding these considerations will help you make informed decisions about your tailnet configuration while planning for future security needs.

## Using grants (recommended)

Grants are the recommended approach for all new tailnets and for updating existing deployments. You should use grants when:

* Building new tailnet policies from scratch.
* Controlling application level permissions.
* Needing cleaner, more maintainable policy files.
* Using [route filtering][docs-via] with the via field.
* Implementing [device posture][docs-device-posture]-based access controls.
* Creating [Kubernetes][docs-kubernetes] impersonation rules.
* Building custom applications that integrate with Tailscale for authentication and authorization.

The grants system is actively developed and will continue to receive new features and improvements. Tailscale's internal tools and many open-source projects such as [TailSQL][xt-gh-tailsql], the [Kubernetes Operator][docs-kubernetes-operator], and [golink][xt-gh-golink] already leverage grants for fine-grained access control.

## Using ACLs

Tailscale will always support ACLs as the first iteration of access control policies. You may continue to use ACLs indefinitely.

You should only use ACLs when:

* Maintaining existing deployments that heavily rely on the ACL syntax.
* Working with tools or scripts that specifically expect the ACL format.
* Needing compatibility with older integrations.

Even in these cases, Tailscale recommends gradually [migrating toward grants][docs-grants-migration], as they offer superior capabilities and a cleaner syntax. Grants and ACLs can coexist in the same policy file during transition periods, allowing for a phased migration approach.

[docs-access-control]: /docs/features/access-control

[docs-acls]: /docs/features/access-control/acls

[docs-device-posture]: /docs/features/device-posture

[docs-grants-app-capabilities]: /docs/features/access-control/grants/grants-app-capabilities

[docs-grants-migration]: /docs/reference/migrate-acls-grants

[docs-grants-syntax]: /docs/reference/syntax/grants

[docs-grants]: /docs/features/access-control/grants

[docs-kubernetes-operator]: /docs/kubernetes-operator

[docs-kubernetes]: /docs/kubernetes

[docs-policy-syntax]: /docs/reference/syntax/policy-file

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[docs-via]: /docs/features/access-control/grants/grants-via

[xt-gh-golink]: https://github.com/tailscale/golink

[xt-gh-tailsql]: https://github.com/tailscale/tailsql

[xt-wiki-json]: https://en.wikipedia.org/wiki/JSON
