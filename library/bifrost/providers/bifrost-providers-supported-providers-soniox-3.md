---
title: "Soniox: Events"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/soniox.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Soniox: Events."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-soniox.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-soniox-2.md
---

# Soniox

> Source: https://docs.getbifrost.ai/providers/supported-providers/soniox.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Soniox: Events.

## Events

| Client event | Sent to Soniox |
| - | - |
| input_audio_buffer.append | A binary audio frame |
| input_audio_buffer.commit | {"type":"finalize"}. Refused when no audio was sent since the last commit |
| input_audio_buffer.clear | Nothing. Accepted only when no audio was sent since the last commit, because Soniox cannot discard audio |

| Soniox | Client event |
| - | - |
| Non-final tokens | conversation.item.input_audio_transcription.delta. delta is the finished words that add to what was sent, and transcript is the whole partial text |
| An <end> token (Soniox ended the utterance) | input_audio_buffer.committed, then conversation.item.input_audio_transcription.completed |
| A <fin> token (the answer to a commit) | The same events for the committed segment, without committed. If an <end> token already completed the commit, <fin> completes only the text after it, as a segment of its own, and sends nothing when there is none |
| Error frame | An error event |

completed.usage is {"type":"duration","seconds":...}: the audio Soniox had processed when the segment ended, less what earlier segments reported.

A session that sets session.bifrost.extensions to true also receives bifrost.transcription.words after each completed segment that has words. Each word carries its timing and, when Soniox identifies speakers, a speaker. language is on the event, taken from the first token that has one.
