---
title: "Streaming"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/framework/streaming.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Streaming."
relates_to:
  - by-subject/bifrost/architecture/bifrost-architecture-framework-streaming-2.md
---

# Streaming

> Source: https://docs.getbifrost.ai/architecture/framework/streaming.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Streaming.

> Framework utility for aggregating and processing real-time stream chunks from AI providers

## Overview

The Streaming package (framework/streaming) is a core utility within Bifrost designed to handle real-time data streams from AI providers. It provides a robust and efficient mechanism for plugins like [Logging](by-subject/bifrost/features/bifrost-features-observability-default.md), [OTel](by-subject/bifrost/features/bifrost-features-observability-otel.md), and [Maxim](by-subject/bifrost/features/bifrost-features-observability-maxim.md) to process, aggregate, and format streaming responses for chat completions, transcriptions, and other real-time AI interactions.

```mermaid theme={null}
sequenceDiagram
    participant Plugin
    participant BC as Bifrost Core
    participant Accumulator

    BC->>Plugin: PreLLMHook(StreamingRequest)
    activate Plugin
    Plugin->>Accumulator: CreateStreamAccumulator(requestID)
    activate Accumulator
    Accumulator-->>Plugin: ack
    deactivate Accumulator
    Plugin-->>BC: return
    deactivate Plugin

    loop For each response chunk
        BC->>Plugin: PostLLMHook(StreamChunk)
        activate Plugin
        Plugin->>Accumulator: ProcessStreamingResponse(StreamChunk)
        activate Accumulator
        alt Is NOT Final Chunk
            Accumulator-->>Plugin: return {Type: Delta}
        else Is Final Chunk
            Accumulator->>Accumulator: buildCompleteResponse()
            Accumulator-->>Plugin: return {Type: Final, CompleteData}
        end
        deactivate Accumulator
        Plugin-->>BC: return
        deactivate Plugin
    end

```

Its primary purpose is to simplify the complexity of handling chunked data, ensuring that plugins can work with complete, well-structured responses without needing to implement their own aggregation logic.

## How It Works

The streaming package uses an Accumulator to manage the lifecycle of a streaming operation. This process is designed to be highly efficient, using sync.Pool to reuse objects and minimize memory allocations.

1. Initialization: When a plugin that needs to process streams (like logging or otel) is initialized, it creates a new streaming.Accumulator.

2. Stream Start: In the PreLLMHook phase of a request, if the request is identified as a streaming type, the plugin calls accumulator.CreateStreamAccumulator(requestID, timestamp) to prepare a dedicated buffer for the incoming chunks of that request.

3. Chunk Processing: In the PostLLMHook phase, as each chunk of the streaming response arrives, the plugin passes it to accumulator.ProcessStreamingResponse().
   * For each delta chunk, the accumulator appends it to the buffer associated with the request ID.
   * The accumulator handles different types of streams, including chat, audio, and transcriptions, using specialized logic to correctly piece together the data. For example, it accumulates text deltas, tool call argument deltas, and other parts of the message.

4. Finalization: When the final chunk of the stream is received (indicated by a finish_reason or other provider-specific signal), ProcessStreamingResponse performs the final assembly.
   * It reconstructs the complete ChatMessage or other response object from all the stored chunks.
   * It calculates total token usage, cost, and latency.
   * It returns a ProcessedStreamResponse object with StreamResponseTypeFinal and the complete, structured AccumulatedData.

5. Cleanup: Once the final response is processed, the accumulator cleans up all buffered chunks for that request ID, returning them to the sync.Pool for reuse.
