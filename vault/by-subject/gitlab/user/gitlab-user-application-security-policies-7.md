---
title: "Policies: Policy editor"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/policies
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Policies: Policy editor."
relates_to: ["gitlab-user-application-security-policies", "gitlab-user-application-security-policies-6", "gitlab-user-application-security-policies-8"]
---

# Policies

> Source: https://docs.gitlab.com/user/application_security/policies · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Policies: Policy editor.

## Policy editor

The policy editor has two modes:

- Rule mode: Construct and preview policy rules using rule blocks and related controls.
- YAML mode: Enter a policy definition in YAML format. Suitable for expert users and cases that
  the rule mode doesn't support.

You can switch between rule mode and YAML mode at any time. If your YAML has errors or
unsupported data, rule mode turns off automatically. Fix the YAML first to use rule mode again.

Use the policy editor to create, edit, and delete policies:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Secure** > **Policies**.
   - To create a new policy, select **New policy** in the **Policies** page header,
     then select the policy type.
   - To edit an existing policy, select **Edit policy** in the selected policy drawer.

1. Select **Configure with a merge request** to save and apply the changes.

   The policy's YAML is validated and any resulting errors are displayed.

1. Review and merge the resulting merge request.

   If you are a project owner and a security policy project is not associated with this project,
   a security policy project is created and linked to this project when the merge request is created.

> [!warning]
> GitLab synchronizes policy changes only when you merge a merge request into the security policy
> project.
> If you edit the `policy.yml` file directly, for example with a Git commit, the Commits API, or
> an automated script, and push the change to the default branch without a merge request, GitLab
> does not synchronize the policy.
> To ensure your changes take effect, use the policy editor, or open and merge a merge request for
> any direct edits to `policy.yml`.

## Standard and advanced editor layouts

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/450705) in GitLab 17.8.

{{< /history >}}

The policy editor has two layouts that determine how rule mode and YAML mode are presented:

- Standard editor: Displays rule mode and YAML mode as separate tabs.
  Select a tab to switch between views.
  When in rule mode, a read-only YAML preview appears in the sidebar.
- Advanced editor: Displays rule mode and YAML mode side by side in a resizable split view.
  Changes in one panel are reflected in the other in real time. You can:

  - Drag the divider to resize the panels.
  - Collapse either panel to focus on one view.
  - To reset the panel sizes, select the divider twice.

Your preferred panel size is saved across sessions.

To switch between the standard and advanced editor layouts:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Secure** > **Policies**.
   - To create a new policy, select **New policy** in the **Policies** page header,
     then select the policy type.
   - To edit an existing policy, select **Edit policy** in the selected policy drawer.

1. At the top of the policy editor, select **Enable advanced editor** or **Enable standard editor**.

Your preference is saved to your user account and persists across sessions.
