---
title: "Create and Connect API Keys: Kucoin"
category: general
audience: agent
tags: ["3commas-help-api"]
source_url: https://help.3commas.io/en/articles/16281186-create-and-connect-api-keys
last_reviewed: 2026-11-25
verified_against: "help.3commas.io API articles snapshot 2026-11-25"
task: "Use Create and Connect API Keys: Kucoin."
relates_to:
  - by-subject/3commas-help-api/general/3commas-help-api-articles-16281186-create-and-connect-api-keys.md
---

# Create and Connect API Keys

> Source: https://help.3commas.io/en/articles/16281186-create-and-connect-api-keys · Verified against: help.3commas.io API articles snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create and Connect API Keys: Kucoin.

## Kucoin

1. Log in to your Kucoin account.
2. Move cursor over your profile icon and select "API Management".
3. Select "Create API".
4. Choose "Link Third-Party Applications" and find "3Commas" in the Name of Third-Party app field. Create "API name" and "Passphrase" below. Enable "Spot Trading", "Futures Trading"(optional) and "Unified Account"(optional).
5. Finally, set "IP Restriction" to "No".
6. When you are all set, copy your API Key and API Secret Key, and insert them under 3Commas > My Exchanges > Add exchange > Kucoin.

## Gate.io

1. Log in to your Gate.io account.
2. Move cursor over your profile icon and select "API Management".
3. Click "Create API Key".
4. On next page, create the API name. If you want to create permanent API Key, you will need to link our whitelisted IP addresses in the "IP Permissions" field. Otherwise, your API Key will be active for only 90 days.

   In the API Key Type section, enable "API v4 Key". Account type should be "Trading Account". In Permissions, choose "Spot Trade" / "Perpetual Futures" and "Delivery Futures", depending on your market choice. Choose "Wallet" as well. Next to each Permission, enable "Read and Write". Click "Submit" when done.
5. Copy your API Key and API Secret Key, and insert them under 3Commas > My Exchanges > Add exchange > Gate.io.

## Bitget

1. Log in to your Bitget account.
2. Move your cursor over profile icon and select "API Keys".
3. Select "Create API Key".
4. Create an API name (Note) and Passphrase (you will need to enter this password when connecting the API to 3Commas). Enable "Read-write" in the Permission settings field.

5. In the Permission type, select between permissions for "Futures" and "Spot". For Futures, select "Orders" and "Holdings". For Spot, select "Trade".
6. For both Futures and Spot, you will need to select "Manage" in the Sub-accounts section. Provide IP Addresses (if available). Click "Next".
7. Copy your API Key and API Secret Key, and insert them under 3Commas > My Exchanges > Add exchange > Bitget.

## Coinbase

1. Log in into your Coinbase account.
2. Click on the profile icon and select "My preferences".
3. Go to the API tab and click on "Create API Key".
4. Create API Key name. In the IP whitelist field, provide our whitelisted IP addresses (if available). In the restrictions section, enable "Trade".
5. Copy your API Key and API Secret Key, and insert them under 3Commas > My Exchanges > Add exchange > Coinbase.

   IMPORTANT!
   It may take up to 48 hours for your API keys to activate. You won't be able to connect the exchange to 3Commas until this period has passed.

## Hyperliquid

See step-by-step guide on how to connect MetaMask, Trust Wallet, Rabby or Rainbow to Hyperliquid here:
https://help.3commas.io/en/articles/16281180-how-to-connect-web3-wallets-to-3Commas-using-hyperliquid

1) Make sure that Arbitrum chain is already added to your wallet.
2) In order to connect wallet, you will need to Enable trading on Hyperliquid, by depositing 100$ to the wallet and clicking "Enable trading" in the trading terminal.
3) Most-likely you will need to have some ETH in Arbitrum chain in order to pay fees for the first USDC transfer to Hyperliquid.
4) Hyperliquid allows only up to 3 APIs.

5) Hyperliquid API keys expire ~6 months after connection to 3Commas

1. In your 3Commas account go to My Exchanges > Add exchange > Hyperliquid.
2. Click Connect Wallet and choose your preferred wallet.

   * To connect via mobile, select WalletConnect and scan the QR code.
   * If you're using a browser extension, compatible wallets (e.g., MetaMask, Trust Wallet) will appear automatically.
   * Click Search to browse all supported wallets, including Rainbow, Rabby, OKX Wallet, and more.
3. Once selected wallet is connected, click Authorize Trading Access.
4. Confirm 2 signature requests:

If everything went correct, you should be able to see the following window:

Did this answer your question?

Table of contents
