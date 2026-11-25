---
title: "GitLab Duo Agentic Chat: Block domains for web search"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Agentic Chat: Block domains for web search."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat-11.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat-13.md
---

# GitLab Duo Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Agentic Chat: Block domains for web search.

## Block domains for web search

Block domains so that Chat does not search or read them when web search is on.
Subdomains are blocked too, so example.com also blocks docs.example.com.

You can block up to 100 domains.
Enter each domain without a scheme or path, for example example.com.
IP addresses and names without a dot, such as localhost, are not supported.
A leading *. and a trailing . are removed.
Use ASCII characters only, and enter internationalized domain names in their punycode form,
for example xn--mnchen-3ya.de.
Domains with an internationalized top-level domain, such as example.xn--p1ai, are not supported.

Prerequisites:

- On GitLab.com, you must have the Owner role for the top-level group.
- On GitLab Self-Managed and GitLab Dedicated, you must have administrator access.

To block domains, set domainSettingType to WEB_SEARCH_DENIED in one of these GraphQL mutations:

- On GitLab.com, [aiDomainSettingsNamespaceUpdate](https://docs.gitlab.com/api/graphql/reference/mutations.md#aidomainsettingsnamespaceupdate)
  for the top-level group.
- On GitLab Self-Managed and GitLab Dedicated,
  [aiDomainSettingsInstanceUpdate](https://docs.gitlab.com/api/graphql/reference/mutations.md#aidomainsettingsinstanceupdate).

## Turn web search on or off in a conversation

Turn web search on or off in a conversation to choose whether Chat searches the web for an answer.
Chat saves the setting with the conversation. When you start a new conversation, web search
starts with the setting you last chose in your browser. If you have not chosen a setting,
web search is on.

Prerequisites:

- On GitLab.com, a group Owner must allow web search for the top-level group.
- On GitLab Self-Managed and GitLab Dedicated, an administrator must
  allow web search for the instance.

To turn web search on or off:

1. In GitLab, open a new or existing Chat conversation.
1. In the Chat message box, select Add or enable .
1. Turn the Web search toggle on or off.

## Search services

The search service that Chat uses depends on the provider of the selected model:

| Model provider | Search service |
| -------------- | -------------- |
| Anthropic | The Anthropic web search and web fetch tools. |
| OpenAI | The OpenAI built-in web search tool. |
| Google Vertex AI and other providers | The Amazon Bedrock AgentCore web search connector, which runs in the AWS us-east-1 region. With a self-hosted AI Gateway, web search with these models works only if the AI Gateway is configured to use the connector. |

For Anthropic models, Chat can read up to five web pages for each request.

## Audit events

Web search creates the following audit events:

- web_search_enabled_updated: A user changes the Allow web search setting for a group.
- web_search_denied_domains_updated: A user changes the blocked domains for a group.
- ai_setting_updated: An administrator changes the Allow web search setting or the blocked domains for an instance.
- ai_web_search_invoked: Chat runs a web search.

For more information, see [audit event types](https://docs.gitlab.com/user/compliance/audit_event_types.md).
To view web searches in agent sessions, see [AI audit events](https://docs.gitlab.com/user/ai-governance/ai-audit-events.md).

## Prompt caching

- Introduced in GitLab 18.7.

Prompt caching is enabled by default, and only works when the selected Agentic
Chat model is from Anthropic or is an Anthropic model served through Vertex.

When prompt caching is enabled, chat prompt data is temporarily stored in memory
by the model vendor.

Prompt caching significantly improves latency by avoiding the
re-processing of cached prompt and input data.

You can [turn prompt caching on or off](by-subject/gitlab/user/gitlab-user-gitlab-duo-data-usage.md):

- On GitLab.com: For a top-level group.
- On GitLab Self-Managed: For an instance.

This setting applies to all GitLab Duo Agent Platform features.
