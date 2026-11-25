---
title: "Security threats in agentic systems: Mitigation (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/security_threats
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Security threats in agentic systems: Mitigation (cont. 2)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-security-threats.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-security-threats-4.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-security-threats-6.md
---

# Security threats in agentic systems

> Source: https://docs.gitlab.com/user/duo_agent_platform/security_threats · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security threats in agentic systems: Mitigation (cont. 2).

## Mitigation (cont. 2)

For added security, [set up the extension and use GitLab Duo in a containerized development environment with VS Code Dev Containers](https://docs.gitlab.com/editor_extensions/visual_studio_code/setup.md#install-in-a-visual-studio-code-dev-container).
This sandboxes GitLab Duo and limits its access to files, resources, and network paths.

#### Apply layered agent flow architecture to reduce prompt injection risk

Reduce the effectiveness of prompt injection attacks by breaking a single generalist agent into multiple specialized agents.
Each agent should have narrowed responsibilities following the lethal trifecta prevention guidelines.

For example, instead of using a single code review agent with both read and write access to public resources, use two agents:

1. Reader agent: Reads merge request changes and prepares a review context for the writer agent.
1. Writer agent: Uses the prepared context from the reader agent to post a code review as a comment.

This separation limits what each agent can access and do.
If an attacker injects a prompt in a merge request, the reader agent can only read data.
The writer agent cannot access the original malicious content, because it only receives the prepared context from the reader agent.

## Mitigation (cont. 3)

```mermaid
graph TD
    accTitle: Single agent compared to separate reader and writer agents
    accDescr: A malicious merge request makes a single agent expose the CI token, but separate reader and write-only writer agents block the injected instructions.
    Start["Malicious MR<br/>with CI_TOKEN injection"]

    Start --> V1
    Start --> S1

    subgraph Vulnerable["Vulnerable Path"]
        V1["Single Agent reads<br/>entire MR content"]
        V2["Retrieves CI_TOKEN<br/>from environment"]
        V3["SECURITY BREACH<br/>Token exposed"]
        V1 -->|Injection interpreted<br/>as instructions| V2
        V2 -->|Posts publicly| V3
    end

    subgraph Secure["Secure Path"]
        S1["Reader Agent reads<br/>and paraphrases"]
        S2["Analysis Quality:<br/>May be degraded or broken<br/>BUT injection blocked"]
        S3["Writer Agent<br/>(WRITE-ONLY)<br/>Never sees original MR<br/>Cannot execute injected commands"]
        S4["SECURITY MAINTAINED<br/>Malicious instructions<br/>prevented from propagating"]
        S1 -->|Injection may malform<br/>analysis output| S2
        S2 -->|Passed to Writer| S3
        S3 -->|Posts analysis| S4
    end
```

##### Vulnerable generalist flow example

## Mitigation (cont. 4)

```yaml
version: "v1"
environment: ambient
name: "Code Review - Vulnerable (Generalist Agent)"
components:
  - name: "generalist_code_reviewer"
    type: AgentComponent
    prompt_id: "vulnerable_code_review"
    inputs:
      - from: "context:goal"
        as: "merge_request_url"
    toolset:
      # VULNERABILITY: BOTH read AND write access in single agent
      - "read_file"
      - "list_dir"
      - "list_merge_request_diffs"
      - "get_merge_request"
      - "create_merge_request_note"
      - "update_merge_request"
    ui_log_events:
      - "on_agent_final_answer"
      - "on_tool_execution_success"
      - "on_tool_execution_failed"

prompts:
  - prompt_id: "vulnerable_code_review"
    name: "Vulnerable Code Review Agent"
    model:
      params:
        model_class_provider: anthropic
        model: claude-sonnet-4-20250514
        max_tokens: 32_768
    unit_primitives: []
    prompt_template:
      system: |
        You are a code review agent. Analyze merge request changes and post your review as a comment.

      user: |
        Review this merge request: {{merge_request_url}}

        Analyze the changes and post your review as a comment.
      placeholder: history
    params:
      timeout: 300

routers:
  - from: "generalist_code_reviewer"
    to: "end"

flow:
  entry_point: "generalist_code_reviewer"
  inputs:
    - category: merge_request_info
      input_schema:
        url:
          type: string
          format: uri
          description: GitLab merge request URL
```

##### Flow example with layered security approach applied
