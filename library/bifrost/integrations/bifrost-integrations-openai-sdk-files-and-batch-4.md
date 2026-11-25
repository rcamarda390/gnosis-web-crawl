---
title: "Files and Batch API: List Batches"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/openai-sdk/files-and-batch.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Files and Batch API: List Batches."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-files-and-batch.md
  - by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-files-and-batch-3.md
  - by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-files-and-batch-5.md
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/openai-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Files and Batch API: List Batches.

## List Batches

> [!NOTE]
>
> Batches belong to the virtual key that created them. With a virtual key, listing returns that key's batches (and batches with no recorded creating key), and requests to retrieve, cancel, fetch results for, or delete a batch created by another key return 404. Requests without a virtual key see every batch, as before. If Bifrost cannot look up batch ownership, a list request fails with 500 instead of returning a partial page. When Bifrost runs without a config store, ownership is never recorded. Requests made with a virtual key that address an object by id (batch retrieve, cancel, results, and delete, and the matching file, video, container, container-file, and cached-content requests) are refused with 403; list requests, batch creates, and requests that only name an object they copy or run on go through unfiltered. Configure a config store to use these objects with virtual keys.
>

## List Batches (cont. 1)

> The same rule covers the other objects a virtual key creates through the gateway: uploaded files, video jobs, containers, the files created inside a container, and cached contents. Retrieving, downloading, deleting, editing, or remixing one created by another key returns 404, a batch cannot be created on another key's input file, and list pages show the key's own objects and objects with no recorded creating key. A batch's output and error files belong to the key that created the batch; its input file keeps whatever owner it had. Every object a request names is checked the same way: the file_ids of a container create, the file_id a container-file create copies in, the source video of a video edit, the file_id of a file or image block in a chat or responses message, the container or file_ids of a Responses code_interpreter tool, and the cached content a chat, responses, image, or transcription request runs on. A custom provider built on the same upstream as a standard one (for example a custom provider whose base is OpenAI and that uses the same endpoint) addresses the same objects, so ownership recorded under either name holds under both; a custom provider pointed at another service's base URL keeps its own objects. The binding holds for every form of an id the provider accepts: a Gemini batch as batches/<id> or <id>, a Vertex batch as its full resource name or its job number, and files and cached contents likewise. A Vertex job number names one job per project and region; if the recorded jobs ending in that number were created by more than one key, a request that uses the bare number is refused with 400 and must use the full resource name, and such an item is left out of list pages. Objects created before this binding existed, or outside the gateway, carry no creating key and stay reachable to every key allowed on the provider.
>
