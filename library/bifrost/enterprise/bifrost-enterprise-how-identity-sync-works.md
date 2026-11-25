---
title: "How Identity Sync Works"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use How Identity Sync Works."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works-2.md
---

# How Identity Sync Works

> Source: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Identity Sync Works.

> How Bifrost keeps users, roles, teams, business units, and access profiles in step with your identity provider: what happens at sign-in, over SCIM, and in the background, and what happens when access is removed.

## Overview

Once you connect an identity provider (IdP), your IdP decides who can use Bifrost and what they get. This page explains how that works day to day: what happens when someone signs in, when your IdP pushes a change over SCIM, when someone's role or group is removed, and when someone leaves.

Customers are the one exception. You manage them in Bifrost, and users reach them through their teams and business units.

If you are setting up a provider for the first time, start with [User Provisioning](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md) and your [IdP setup guide](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md).

## The three ways changes arrive

| Channel | When it runs | What it does |
| - | - | - |
| Sign-in | Every time a user signs in, and when their session refreshes | Reads the claims in the user's sign-in token and applies your mapping rules. |
| SCIM push | In real time, whenever your IdP sends a change | Applies the user attributes and group memberships your IdP pushes. |
| Background sync | On a schedule (only when SCIM Provisioning is off) | Re-reads users from your IdP so changes land even for people who haven't signed in. |

You choose how sign-in and SCIM share the work with the claims sync mode, described in Choosing a sync mode.

## Choosing a sync mode

| Mode | Shown as | Who decides | Best for |
| - | - | - | - |
| SCIM Provisioning off | - | Sign-in claims, plus background sync | IdPs without SCIM, or setups that don't need real-time push |
| SCIM Provisioning on: both | SCIM and login claims (default) | Sign-in claims and SCIM. Whichever ran last wins. | IdPs that send the same user data over SCIM and in the sign-in token, such as when moving onto SCIM gradually |
| SCIM Provisioning on: SCIM only | SCIM only - ignore login claims | SCIM alone. Sign-in ignores the token's claims and re-applies your mapping rules to what SCIM last sent. | Organizations that want one source of truth, with deprovisioning fully owned by SCIM |

> [!WARNING]
>
> In both mode, your IdP's SCIM push and its sign-in token must agree. Any attribute or group you send over SCIM should also
> appear in the sign-in claims, with the same values. Bifrost keeps one stored copy of each user's attributes and doesn't merge
> the two: a SCIM push overwrites what the token sent, and the next sign-in overwrites what SCIM sent. A mismatch makes a user's
> role, teams, or business units flip each time they sign in and each time your IdP pushes. If you can't keep the two in sync,
> use SCIM only.

What changes between the modes:

## Choosing a sync mode (cont. 1)

| | SCIM Provisioning off | Both | SCIM only |
| - | - | - | - |
| A user who hasn't been provisioned yet signs in | Created on the spot | Created on the spot | Refused until your IdP pushes them over SCIM |
| Sign-in updates role, teams, business units, profiles | Yes, from the token claims | Yes, from the token claims | Yes, from what SCIM last sent. Token claims are ignored. |
| Sign-in can remove a membership SCIM created | - | Yes, when the token sends a new value for an attribute your rules map | Only when you've changed your mapping rules since SCIM's last push. Team and business unit memberships from SCIM groups are kept. |
| Background sync runs | Yes | No | No |
| What can remove a user | Background sync, or a failed session refresh when your IdP reports the user inactive | SCIM, or a failed session refresh when your IdP reports the user inactive | SCIM only |
