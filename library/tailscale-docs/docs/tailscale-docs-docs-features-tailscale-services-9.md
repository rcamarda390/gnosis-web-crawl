---
title: "Tailscale Services: Additional information"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-services.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Services: Additional information."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services-8.md
---

# Tailscale Services

> Source: https://tailscale.com/docs/features/tailscale-services.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Services: Additional information.

## Additional information

* Use the [Services endpoint][co-api-tailscale-services] in the [Tailscale API][docs-api] to manage Services for your tailnet.
  * [List all services][co-api-tailscale-services-get-services]
  * [Get a service][co-api-tailscale-services-get-servicename]
  * [Update a service][co-api-tailscale-services-put-servicename]
  * [Delete a service][co-api-tailscale-services-delete-servicename]
  * [List devices hosting a service][co-api-tailscale-services-get-servicename-devices]
  * [Get approval status of service on a device][co-api-tailscale-services-get-servicename-deviceid-approved]
  * [Update approval status of service on a device][co-api-tailscale-services-post-servicename-deviceid-approved]
* For more information about using the [tsnet][docs-tsnet] package and Server.ListenService with Go programs, refer to [tsnet server][docs-tsnet-server].
* For a complete example that uses Server.ListenService and ServiceModeHTTP with Tailscale Services, refer to [tsnet and Tailscale Services][docs-tsnet-services].

[co-api-tailscale-services-delete-servicename]: /api#tag/services/DELETE/tailnet/{tailnet}/services/{serviceName}

[co-api-tailscale-services-get-servicename-deviceid-approved]: /api#tag/services/GET/tailnet/{tailnet}/services/{serviceName}/device/{deviceId}/approved

[co-api-tailscale-services-get-servicename-devices]: /api#tag/services/GET/tailnet/{tailnet}/services/{serviceName}/devices

[co-api-tailscale-services-get-servicename]: /api#tag/services/GET/tailnet/{tailnet}/services/{serviceName}

[co-api-tailscale-services-get-services]: /api#tag/services/GET/tailnet/{tailnet}/services

[co-api-tailscale-services-post-servicename-deviceid-approved]: /api#tag/services/POST/tailnet/{tailnet}/services/{serviceName}/device/{deviceId}/approved

[co-api-tailscale-services-put-servicename]: /api#tag/services/PUT/tailnet/{tailnet}/services/{serviceName}

[co-api-tailscale-services]: /api#tag/services

[docs-api]: /docs/reference/tailscale-api

## Additional information (cont. 1)

[docs-grants]: /docs/features/access-control/grants

[docs-install-unstable]: /docs/install/unstable

[docs-macos-variants-tailscaled]: /docs/concepts/macos-variants#open-source-tailscaled-variant

[docs-macos-variants]: /docs/concepts/macos-variants

[docs-magicdns]: /docs/features/magicdns

[docs-magicroute]: /docs/features/magicroute

[docs-osi-model]: /docs/concepts/tailscale-osi

[docs-policy-syntax-auto-approvers]: /docs/reference/syntax/policy-file#autoapprovers

[docs-policy-syntax-tests]: /docs/reference/syntax/policy-file#tests

[docs-route-selection]: /docs/features/route-selection

[docs-serve-examples]: /docs/reference/examples/serve

[docs-subnets-approve]: /docs/features/subnet-routers#enable-subnet-routes-from-the-admin-console

[docs-tags]: /docs/features/tags

[docs-tailscale-serve]: /docs/reference/tailscale-cli/serve

[docs-tailscale-services-configuration-file]: /docs/reference/tailscale-services-configuration-file

[docs-tailscale-set]: /docs/reference/tailscale-cli#set

[docs-tailscale-status]: /docs/reference/tailscale-cli#status

[docs-tsnet-server]: /docs/reference/tsnet-server-api

[docs-tsnet-services]: /docs/features/tsnet/how-to/register-service

[docs-tsnet]: /docs/features/tsnet

[docs-userspace-networking]: /docs/reference/kernel-vs-userspace-routers#userspace-netstack-mode

[xt-http-server]: https://www.npmjs.com/package/http-server

[xt-jq]: https://jqlang.org/
