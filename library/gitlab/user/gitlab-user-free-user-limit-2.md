---
title: "Free tier user and group limits: Include a group in an organization's subscription"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/free_user_limit
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Free tier user and group limits: Include a group in an organization's subscription."
relates_to:
  - by-subject/gitlab/user/gitlab-user-free-user-limit.md
---

# Free tier user and group limits

> Source: https://docs.gitlab.com/user/free_user_limit · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Free tier user and group limits: Include a group in an organization's subscription.

## Include a group in an organization's subscription

If you have multiple groups in your organization, they might have a
combination of paid (Premium or Ultimate tier) and Free tier subscriptions.
When a group with a Free tier subscription exceeds the user limit, their
namespace becomes [read-only](by-subject/gitlab/user/gitlab-user-read-only-namespaces.md).

To remove user limits on groups with Free tier subscriptions, include those groups
in your organization's subscription:

1. To check if a group is included in the subscription,
   [view that group's subscription details](https://docs.gitlab.com/subscriptions/manage_subscription.md#view-subscription).

   If the group has a Free tier subscription, it is not included in your organization's
   subscription.

1. To include a group in your paid Premium or Ultimate tier subscription,
   [transfer that group](https://docs.gitlab.com/user/group/manage.md#transfer-a-group) to your
   organization's top-level namespace.

If the five-user limit has been applied to your group even though you have
a paid subscription in the Premium or Ultimate tier, make sure that
[your subscription is linked](https://docs.gitlab.com/subscriptions/manage_subscription.md#link-subscription-to-a-group)
to either of the following:

- The correct top-level namespace.
- Your [Customers Portal](https://docs.gitlab.com/subscriptions/billing_account.md) account.

## Impact of transferred groups on subscription costs

When you transfer a group to your organization's subscription, this might
increase your seat count. This could incur additional costs for your subscription.

For example, your company has Group A and Group B:

- Group A has a paid Premium or Ultimate tier subscription and has five users.
- Group B has a Free tier subscription and has eight users, four of which are
  members of Group A.
- Group B is a read-only state because it exceeds the five-user limit.
- You transfer Group B to your company's subscription to remove the read-only state.
- Your company incurs an additional cost of four seats for the
  four members of Group B that are not members of Group A.

Users that are not part of the top-level namespace require additional seats to
remain active. For more information, see
[buy seats for your subscription](https://docs.gitlab.com/subscriptions/manage_seats.md#buy-more-seats).

## Increase the five-user limit

On the Free subscription tier on GitLab.com, you cannot increase the limit of five users on
top-level groups with private visibility.

For larger teams, you should upgrade to the paid Premium or Ultimate tiers. These tiers
do not limit users and have more features to increase team productivity. For more
information, see [Upgrade your subscription tier on GitLab Self-Managed](https://docs.gitlab.com/subscriptions/manage_subscription.md#upgrade-subscription-tier).

To try the paid tiers before deciding to upgrade, start a
[free trial](https://gitlab.com/-/trial_registrations/new?glm_source=docs.gitlab.com/user/free_user_limit/)
for GitLab Ultimate.

## Manage members in personal projects outside a group namespace

Personal projects are not located in top-level group namespaces. You can manage
the users in each of your personal projects. You can have more than five
users in your personal projects.

You should [move your personal project to a group](https://docs.gitlab.com/tutorials/move_personal_project_to_group/_index.md)
so that you can:

- Increase the amount of users to more than five.
- Purchase a paid tier subscription, additional compute minutes, or storage.
- Use [GitLab features](https://about.gitlab.com/pricing/feature-comparison/) in the group.
- Start a [free trial](https://gitlab.com/-/trial_registrations/new?glm_source=docs.gitlab.com/user/free_user_limit/) for GitLab Ultimate.
