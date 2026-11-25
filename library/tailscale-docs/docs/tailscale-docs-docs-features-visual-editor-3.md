---
title: "Visual policy editor: Configuration validation"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/visual-editor.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Visual policy editor: Configuration validation."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-visual-editor.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-visual-editor-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-visual-editor-4.md
---

# Visual policy editor

> Source: https://tailscale.com/docs/features/visual-editor.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual policy editor: Configuration validation.

## Configuration validation

The visual editor validates your input as you work. This approach lets you work through complex configurations without interruption. Required fields appear without optional labels because they represent the baseline requirement.

Field-specific validation errors appear near the relevant fields, while validation errors that aren't field-specific appear at the top of the page. Examples of these include failed general tests and failed SSH tests.

## JSON output previews

Most configurations include JSON preview panels showing the HuJSON syntax your selections generate. These previews update immediately as you modify fields. The preview helps you understand how visual selections translate to policy file syntax.

The JSON preview serves several purposes:

* Explore policy file syntax without leaving the visual editor.
* Verify that configurations produce expected output.
* Copy snippets for documentation or team discussions.
* Debug complex configurations by examining generated code.
* Share exact configurations with team members.

The copy button lets you copy the policy JSON to your clipboard for use in version control, documentation, or team collaboration. This feature connects visual and code-based configuration workflows.

> Tip:
>
> JSON previews are available even when the policy file is locked because it's managed through GitOps. You can still view and copy generated HuJSON snippets for reference.

## Feedback

The visual editor continues to evolve with regular feature additions. Your feedback helps prioritize improvements and identify issues.

Select Give feedback from the top of the [Visual editor](https://console.tailscale.com/admin/acls/visual) page to submit suggestions, report bugs, or request features. The product team reviews all submissions and uses them to guide development priorities.

Include specific use cases and workflows in your feedback. The more context you provide, the better the team can understand and address your needs. Screenshots and detailed descriptions help communicate complex issues or feature requests.

[docs-device-posture-postures]: /docs/features/device-posture/postures-and-attributes

[docs-device-posture]: /docs/features/device-posture

[docs-gitops-acls-bitbucket]: /docs/integrations/bitbucket/gitops

[docs-gitops-acls-github]: /docs/integrations/github/gitops

[docs-gitops-acls-gitlab]: /docs/integrations/gitlab/gitops

[docs-gitops]: /docs/gitops

[docs-grants-app-capabilities]: /docs/features/access-control/grants/grants-app-capabilities

[docs-grants-vs-acls]: /docs/reference/grants-vs-acls

[docs-grants]: /docs/features/access-control/grants

[docs-migrate-acls-grants]: /docs/reference/migrate-acls-grants

[docs-policy-syntax-autoapprovers]: /docs/reference/syntax/policy-file#auto-approvers

[docs-policy-syntax-groups]: /docs/reference/syntax/policy-file#groups

[docs-policy-syntax-hosts]: /docs/reference/syntax/policy-file#hosts

[docs-policy-syntax-ipsets]: /docs/features/tailnet-policy-file/ip-sets

[docs-policy-syntax-network-options]: /docs/reference/syntax/policy-file#network-policy-options

[docs-policy-syntax-nodeattrs]: /docs/reference/syntax/policy-file#node-attributes

[docs-policy-syntax-tests-ssh]: /docs/reference/syntax/policy-file#ssh-tests

[docs-policy-syntax-tests]: /docs/reference/syntax/policy-file#tests

[docs-policy-syntax]: /docs/reference/syntax/policy-file

[docs-tags]: /docs/features/tags
