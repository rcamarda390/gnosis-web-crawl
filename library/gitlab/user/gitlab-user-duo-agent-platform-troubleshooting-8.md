---
title: "Troubleshooting the GitLab Duo Agent Platform: Run the configuration diagnostic script (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/troubleshooting
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Troubleshooting the GitLab Duo Agent Platform: Run the configuration diagnostic script (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-troubleshooting.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-troubleshooting-7.md
---

# Troubleshooting the GitLab Duo Agent Platform

> Source: https://docs.gitlab.com/user/duo_agent_platform/troubleshooting · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting the GitLab Duo Agent Platform: Run the configuration diagnostic script (cont. 1).

## Run the configuration diagnostic script (cont. 1)

   ```shell
   docker cp verify_setup.rb <container-id>:/tmp/verify_setup.rb
   docker exec -it <container-id> gitlab-rails runner \
   "load '/tmp/verify_setup.rb'; Gitlab::Duo::Administration::VerifySetup.new('<group/project>').execute"
   ```

Self-compiled (source):

1. Download [verify_setup.rb](https://gitlab.com/gitlab-org/gitlab/-/raw/master/ee/lib/gitlab/duo/administration/verify_setup.rb).
1. Copy the verify_setup.rb file to your GitLab server.
1. Run the script from the GitLab application directory.
   Replace <group/project> with the full path to the project, for example gitlab-org/gitlab.

   ```shell
   sudo -u git bundle exec rails runner \
   "load '/tmp/verify_setup.rb'; Gitlab::Duo::Administration::VerifySetup.new('<group/project>').execute"
   ```

Helm chart (Kubernetes):

1. Download [verify_setup.rb](https://gitlab.com/gitlab-org/gitlab/-/raw/master/ee/lib/gitlab/duo/administration/verify_setup.rb).
1. Copy the verify_setup.rb file into the toolbox pod.
1. Run the script.
   Replace <group/project> with the full path to the project, for example gitlab-org/gitlab.

   ```shell
   # Find the toolbox pod
   kubectl get pods --namespace <namespace> -lapp=toolbox

   kubectl cp verify_setup.rb <namespace>/<toolbox-pod-name>:/tmp/verify_setup.rb
   kubectl exec -it <toolbox-pod-name> -- gitlab-rails runner \
   "load '/tmp/verify_setup.rb'; Gitlab::Duo::Administration::VerifySetup.new('<group/project>').execute"
   ```

## Related topics

- [Troubleshooting GitLab Duo Agentic Chat](https://docs.gitlab.com/user/gitlab_duo_chat/troubleshooting.md)
- [Troubleshooting Code Review Flow](https://docs.gitlab.com/user/duo_agent_platform/flows/foundational_flows/code_review/troubleshooting.md)
- [Troubleshooting GitLab MCP clients](https://docs.gitlab.com/user/gitlab_duo/model_context_protocol/mcp_clients.md#troubleshooting)
- [Troubleshooting the GitLab MCP Server](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-troubleshooting.md)
