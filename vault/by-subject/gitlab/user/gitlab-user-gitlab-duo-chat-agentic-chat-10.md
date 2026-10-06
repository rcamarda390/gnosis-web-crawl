---
title: "GitLab Duo Agentic Chat: Chat feature comparison (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo Agentic Chat: Chat feature comparison (cont. 1)."
relates_to: ["gitlab-user-gitlab-duo-chat-agentic-chat", "gitlab-user-gitlab-duo-chat-agentic-chat-9"]
---

# GitLab Duo Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo Agentic Chat: Chat feature comparison (cont. 1).

## Chat feature comparison (cont. 1)

| Capability                                              | GitLab Duo Non-Agentic Chat |                                                         GitLab Duo Agentic Chat                                                                                                           |
| ------------                                            |------|                                                         -------------                                                                                                          |
| Combine information from multiple sources |               No |                                                            Yes                                                                                                                   |
| Analyze pipeline logs |                                   Yes. Requires GitLab Duo Enterprise add-on. |                          Yes                                                                                                                   |
| Restart a conversation |                                  Yes. Use `/new` or `/reset`. |                             Yes. Use `/new` or, if in the UI, `/reset`.                                                                                       |
| Delete a conversation |                                   Yes, in the chat history.|                                             Yes, in the chat history                                                                                                            |
| Create issues and MRs |                                   No |                                                            Yes                                                                                                                   |
| Use Git read-only commands |                                                 No |                                                            Yes                                                  |

## Chat feature comparison (cont. 2)

| Capability                                              | GitLab Duo Non-Agentic Chat |                                                         GitLab Duo Agentic Chat                                                                                                           |
| ------------                                            |------|                                                         -------------                                                                                                          |
| Use Git write commands |                                                 No |                                                            Yes, UI only                                                  |
| Run Shell commands |                                      No |                                                            Yes, IDEs only                                                                                                        |
| Run MCP tools |                                      No |                                                            Yes, IDEs only                                                                                                          |
| Approve tools for a session |                        No |                                                            Yes, IDEs only                                                                                                          |

[^not-in-ide-chat]: Not available when using GitLab Duo Non-Agentic Chat in the Web IDE.

## Troubleshooting

When working with GitLab Duo Chat, you might encounter issues.

For information on resolving these issues, see [Troubleshooting](troubleshooting.md).

## Feedback

Your feedback is valuable in helping us improve this feature.
Share your experience in [issue 542198](https://gitlab.com/gitlab-org/gitlab/-/issues/542198).

## Related topics

- [Blog: GitLab Duo Chat gets agentic AI makeover](https://about.gitlab.com/blog/gitlab-duo-chat-gets-agentic-ai-makeover/)
