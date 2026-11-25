---
title: "Storage: Purchase more storage"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/storage_usage_quotas
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Storage: Purchase more storage."
relates_to:
  - by-subject/gitlab/user/gitlab-user-storage-usage-quotas.md
  - by-subject/gitlab/user/gitlab-user-storage-usage-quotas-2.md
---

# Storage

> Source: https://docs.gitlab.com/user/storage_usage_quotas · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage: Purchase more storage.

## Purchase more storage

- Tier: Free

To exceed the Free tier 10 GiB limit on your Free GitLab.com namespace,
you can purchase more storage for your personal or group namespace.
If you purchased your subscription through a reseller, contact your reseller to purchase more storage.

To calculate how much storage you need, add up how much each read-only project's usage
exceeds the free quota and purchased storage.
You must purchase the storage increment that exceeds this total.

After your payment is processed, the extra storage is available for your namespace.
The Purchased storage available total is incremented by the amount purchased.
The read-only state for all projects is removed, and their excess usage is deducted from the additional storage.

Prerequisites:

- You must have the Owner role or be a billing account manager.
- The billing account must be linked to the subscription for the personal or group's namespace.
- The subscription must not be purchased through a reseller.

## For your personal namespace

1. In the upper-right corner, select your avatar.
1. Select Edit profile.
1. In the left sidebar, select Usage quotas.
1. In the Storage tab, select Buy storage. You are taken to the Customers Portal.
1. In the Subscription details section, in the Quantity field, enter the desired quantity of storage packs.
1. Select Continue to customer information.
1. In the Customer information section, verify your address.
1. Select Continue to payment method.
1. In the Payment method section, from the dropdown list, select a payment method.
1. Select Review order.
1. Select the Privacy Statement and Terms of Service checkboxes.
1. Select Confirm purchase.

## For your group namespace

If you're using GitLab.com, you can purchase additional storage so your
pipelines aren't blocked after you have used all your storage from your
main quota. You can find pricing for additional storage on the
[GitLab Pricing page](https://about.gitlab.com/pricing/#storage).

If your group already has a storage subscription, the additional storage is added to that subscription and prorated to its end date.

To purchase additional storage for your group on GitLab.com:

Group owner:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Settings > Usage quotas.
1. In the Storage tab, select Buy storage. You are taken to the Customers Portal.
1. In the Subscription details section, in the Quantity field, enter the desired quantity of storage packs.
1. Select Continue to customer information.
1. In the Customer information section, verify your address.
1. Select Continue to payment method.
1. In the Payment method section, from the dropdown list, select a payment method.
1. Select Review order.
1. Select the Privacy Statement and Terms of Service checkbox.
1. Select Confirm purchase.

Billing account manager:

1. Go to [Customers Portal](https://customers.gitlab.com/customers/sign_in).
1. By the relevant subscription, select the vertical ellipsis and then Buy more storage.
1. In the Subscription details section, in the Quantity field, enter the desired quantity of storage packs.
1. Select Continue to customer information.
1. In the Customer information section, verify your address.
1. Select Continue to payment method.
1. In the Payment method section, from the dropdown list, select a payment method.
1. Select Review order.
1. Select the Privacy Statement and Terms of Service checkbox.
1. Select Confirm purchase.
