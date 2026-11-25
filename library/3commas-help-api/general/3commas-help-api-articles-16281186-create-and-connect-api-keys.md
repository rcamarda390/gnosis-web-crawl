---
title: "Create and Connect API Keys"
category: general
audience: agent
tags: ["3commas-help-api"]
source_url: https://help.3commas.io/en/articles/16281186-create-and-connect-api-keys
last_reviewed: 2026-11-25
verified_against: "help.3commas.io API articles snapshot 2026-11-25"
task: "Use Create and Connect API Keys."
relates_to:
  - by-subject/3commas-help-api/general/3commas-help-api-articles-16281186-create-and-connect-api-keys-2.md
---

# Create and Connect API Keys

> Source: https://help.3commas.io/en/articles/16281186-create-and-connect-api-keys · Verified against: help.3commas.io API articles snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create and Connect API Keys.

A short guide on API keys and a tutorial on how to create them on cryptocurrency exchanges.

Updated over 3 weeks ago

Table of contents

## What is an API key?

An API key (Application Programming Interface key) is a code that gets passed in by computer applications. The program or application then calls the API to identify its user, developer or calling program to a website.

## Why do I need an API key?

An API key enables a fast and secure connection between the 3Commas platform and your chosen exchange. This allows 3Commas to place orders and execute trades on your behalf.

Important: When creating an API key on an exchange, please make sure that you provide TRADING access only and DISABLE the withdrawal option. This prevents any third party from withdrawing your funds from the exchange via the API.

## One API for All Markets

When you connect an API key to 3Commas, the system automatically load both your Spot and Futures wallets. The only exceptions are exchanges that require separate API keys for different markets, in which case you will need to generate a unique API key for each market.

## How to Create an API Key on Your Exchange

## Important!

When creating an API key on your exchange and encountering the option to link IP addresses, we recommend checking whether our platform provides whitelisted IP addresses for your exchange.

You can find the IP addresses by navigating to:

3Commas > My Exchanges > Add exchange > Select your exchange
Then check the right side of the screen for the relevant IPs.

Select your exchange from the list:

## OKX

1. Log in to your OKX account.
2. Move cursor over your profile icon and select "API".

3. In the newly opened tab, click "Create APIs".

4. Create API name. In the Used for tab, select "Linking third-party app" and find "3Commas". In Permissions add "Trade". Create "Passphrase" below.

5. Press "Submit all".
6. Copy your API Key and API Secret, and insert them under 3Commas > My Exchanges > Add exchange > OKX.

## Bybit

1. Log in to your Bybit account.
2. Move cursor over your profile icon and select "API".

3. Press "Create New Key".
4. Choose "Connect to Third-Party Applications" and find "3Commas".

5. Select "Read-Write" in API Key Permissions. Enable "Unified Trading" and press "Submit" to create API.

6. Copy your API Key and API Secret, and insert them under 3Commas > My Exchanges > Add exchange > Bybit.

## Binance (incl. Binance Futures)

1. Log in to your Binance account.
2. Click on your profile icon.
3. Press "Account" > "API Management" > "Create API".
4. Uncheck "Default Security Controls" to allow modification of API restrictions. Turn on "Enable Spot & Margin Trading" and "Enable Futures". In the IP access restrictions section, it is recommended and more secure to select "Restrict access to trusted IPs only" and enter our whitelisted IP addresses.
5. When you are all set, copy your API Key and API Secret Key, and insert them under 3Commas > My Exchanges > Add exchange > Binance.

Hint:

If you still do not see your Binance balance on 3Commas, make sure that Multi-Assets Mode is chosen on Binance by opening the Futures trading terminal and choosing Settings.

Then go to Asset Mode and select Multi-Assets Mode.

## Kraken

1. Log in to your Kraken account.
2. Click on your profile icon and select "Settings".

3. Go to the API tab. Choose between Spot and Futures trading API. Select "Create API Key".

   (Spot trading API)

   (Futures trading API)
4. Spot API creation

   Create an API Key name and set permissions as shown in the image below. Provide IP Addresses (if available), then click "Generate key".

   For the Futures API Key, set permissions as shown in the image below, then click "Generate key".
5. When you are all set, copy your API Key and API Secret Key, and insert them under 3Commas > My Exchanges > Add exchange > Kraken.
