---
title: "Routes: Import routes from OpenAPI"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/routes.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routes: Import routes from OpenAPI."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-routes.md
  - by-subject/bifrost/relays/bifrost-relays-routes-6.md
---

# Routes

> Source: https://docs.getbifrost.ai/relays/routes.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routes: Import routes from OpenAPI.

## Import routes from OpenAPI

If the API publishes an OpenAPI (or Swagger) file, you can turn it into routes instead of typing them.

1. In the route table, select Import OpenAPI.
2. Paste the file (JSON or YAML), enter its URL and select Fetch, or upload it.
3. Check the preview: the API's name, version, the number of routes found, and a suggested base URL and authentication method.
4. Select Import N routes, then Apply import to confirm.

Import routes from OpenAPI with a pasted document and its preview highlighted

What the import does:

* Every operation in the file becomes a route. Path parameters such as {id} become *.
* More specific routes are placed above broader ones, so the order is right.
* The imported list replaces the current routes. Routes that the file still lists keep their settings. New routes use the relay's default price.
* Only the routes change. The suggested base URL and authentication are shown for you to copy, not applied.
* A URL is fetched by Bifrost, not your browser, with a size limit and protection against private-network addresses. The file is read once and not stored.

## Next steps

* [Pricing](by-subject/bifrost/relays/bifrost-relays-pricing.md): set the price of the routes you listed.
* [Troubleshooting](by-subject/bifrost/relays/bifrost-relays-troubleshooting.md): a call is refused with 404 and you are not sure why.
