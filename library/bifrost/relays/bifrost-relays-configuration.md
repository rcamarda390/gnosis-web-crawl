---
title: "Create a relay"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Create a relay."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-configuration-2.md
---

# Create a relay

> Source: https://docs.getbifrost.ai/relays/configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Create a relay.

> Register an API with its base URL and secret, then set how Bifrost signs in, which headers it adds, its timeouts and its proxy.

A relay needs two things to start working: the API's base URL and the credential Bifrost signs in with. Everything else (routes, pricing, headers, timeouts) can be added or changed later. The name cannot.

The examples on this page use a relay called web-search that points at https://api.example.com. Replace them with your API's name, URL and secret.

## Create the relay

> [tab] Web UI
>
> 1. Open Relays in the sidebar and select Add Relay.
> 2. Enter a Name. Callers will use /relay/<name>/....
> 3. Enter the Base URL of the API.
> 4. Pick how Bifrost signs in under Authentication, and enter the API Key.
> 5. Select Add Relay.
>
> The Add relay sheet with a name, base URL and authentication method
>
> The new relay appears in the list on the left, with no routes yet. Select Edit Relay Config to change any of the settings below. The settings are split across five tabs: General, Authentication, Advanced, Network and Proxy. Each tab has its own save button.
>
> To create and manage relays over the API, see the [API reference](https://docs.getbifrost.ai/api-reference/relays/create-relay.md).

> [tab] config.json
>
> ```json theme={null}
> {
>   "relays": [
>     {
>       "name": "web-search",
>       "description": "Web search for the research assistant",
>       "base_url": "https://api.example.com",
>       "auth": { "type": "bearer" },
>       "credential": { "value": "env.WEB_SEARCH_API_KEY" }
>     }
>   ]
> }
> ```
>
> env.WEB_SEARCH_API_KEY tells Bifrost to read the key from that environment variable, so the secret stays out of the file.
>
> Bifrost loads relays from config.json at startup, before virtual keys, so a virtual key in the same file can be given access to them. Each relay is matched by name:
>
> * A new name creates the relay.
> * A changed entry updates the stored relay. An unchanged one is left alone.
> * An entry that fails validation is skipped with a warning in the server log. Any stored relay with that name stays as it was.
> * When config.json is the [source of truth](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-source-of-truth.md), stored relays whose name is not in the list are deleted. An explicit empty list ("relays": []) deletes them all; leaving relays out keeps them.

## Create the relay (cont. 1)

> [tab] Helm
>
> bifrost.relays takes the same fields as config.json:
>
> ```yaml theme={null}
> bifrost:
>   relays:
>     - name: web-search
>       description: "Web search for the research assistant"
>       base_url: "https://api.example.com"
>       auth:
>         type: bearer
>       credential:
>         value: "env.WEB_SEARCH_API_KEY"
>
> # Load WEB_SEARCH_API_KEY into the pod from a Kubernetes Secret
> envFrom:
>   - secretRef:
>       name: relay-credentials
> ```
>
> The chart checks each relay against the same schema and refuses to render if two relays share a name. Relays are loaded the same way as from config.json: with bifrost.sourceOfTruth: config.json, relays that are not in the list are deleted; leaving bifrost.relays out keeps them.

## Name and base URL

| Setting | Rules |
| - | - |
| Name | Letters, digits, ., _ and -, up to 64 characters. It becomes part of the address (/relay/<name>/...) and cannot be changed later. |
| Base URL | A full http:// or https:// URL. It may include a path, such as https://speech.example.com/v1, but no query string, #fragment or user:password@. Every call is sent under this URL: a caller's /search becomes https://api.example.com/search. |
| Description | Optional. Shown in the relay list. |
