---
title: "TypeSafe: Images and Box (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/typesafe.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use TypeSafe: Images and Box (cont. 2)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe-3.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe-5.md
---

# TypeSafe

> Source: https://docs.getbifrost.ai/providers/supported-providers/typesafe.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use TypeSafe: Images and Box (cont. 2).

## Images and Box (cont. 2)

> [tab] /typesafe/v1/systemone
>
> The native route takes TypeSafe's own request: an assets map of base64 images in JSON, or, as TypeSafe recommends, a multipart request with the JSON in a part named request and each image in its own file part. A multipart request reaches TypeSafe as multipart, each image under its part name, with its content type read from the bytes as TypeSafe reads them:
>
> ```bash theme={null}
> curl http://localhost:8080/typesafe/v1/systemone \
>   -F 'request={
>     "model": "jev-latest",
>     "state": {"door": "a3f1c2e8-door"},
>     "assets": {"a3f1c2e8-door": {"type": "image", "part": "door-photo"}},
>     "questions": {"person_present": {"type": "noul", "instructions": "Is there a person in door?"}}
>   };type=application/json' \
>   -F 'door-photo=@door-camera.jpg;type=image/jpeg'
> ```

TypeSafe judges the images themselves: an image that is not PNG or JPEG, and size, dimension, and unreferenced-asset limits, return TypeSafe's own 400 or 413, passed through unchanged. Bifrost rejects only a request it cannot build: an asset naming a file part the request does not carry, a file part or form field no asset names, a repeated part name, a part outside a multipart request, an asset type other than image, data_base64 that is not valid base64, an image part with an id but no data (TypeSafe does not fetch URLs), an image part's name in a JSON request or with no matching file part, and an id used twice. Images sent by reference work only with TypeSafe and Databricks' [System One models](by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks.md). Bifrost does not refuse them for other providers, but those providers do not read them: a provider that needs an image_url rejects the part, and one that receives TypeSafe's request shape as is, such as Azure, returns its own error for assets. Inline input_image parts without an id keep working on the providers that read inline images.

## Images and Box (cont. 3)

> [!NOTE]
>
> Large-payload mode streams an oversized request body to TypeSafe without parsing it, so Bifrost cannot see its images. To send one, forward the client's own TypeSafe-Danger-Zone-Images header by adding it to the header allowlist, or send it as x-bf-eh-typesafe-danger-zone-images.

## Field Mapping Reference

How Bifrost's /v1/decisions request reaches TypeSafe's native /v1/systemone API, and how the answers come back.
