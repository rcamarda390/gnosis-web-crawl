# Advanced Trade INTX Perpetuals — Retired
> [!WARNING]
>
> \*\*Retired.\*\* INTX perpetuals trading through the Advanced Trade API ended on October 1, 2026. International derivatives now trade on the [Deribit-powered gateway](https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/overview.md).
>
> The INTX perpetuals endpoints below no longer serve derivatives trading, and this page is kept for reference only. To trade, build against the new gateway. See the [Migration Overview](https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/overview.md).
The Advanced Trade API supported trading INTX perpetuals via the following endpoints (for users in eligible regions):
\* [Order Management](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/create-order.md)
\* [Market Data](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/products/get-best-bid-ask.md)
\* [Perpetuals-specific](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/get-perpetuals-portfolio-summary.md)
For an overview of our perpetual futures trading offering, see the Coinbase [help pages](https://help.coinbase.com/en/coinbase/trading-and-funding/derivatives/pf-intro).
> [!NOTE]
>
> eligibility
>
> To use the Advanced Trade API, you must be in an eligible region and successfully [onboard](#onboarding-requirements). In addition, all perpetual orders are subject to a 10 USDC min notional value.
## API Authentication
[API key authentication](https://docs.cdp.coinbase.com/coinbase-app/authentication-authorization/api-key-authentication.md) explains how to authenticate requests to the Advanced REST API endpoints and WebSocket server channels.
## Onboarding Requirements
For users in eligible regions, getting access to perpetual futures functionality requires completing a few additional onboarding steps in our [Advanced Trade UI](https://www.coinbase.com/advanced-trade/perpetuals/BTC-PERP-INTX), from the right-hand side of the BTC-PERP market page.
## Transferring Collateral for Margin
To trade perpetual futures, you must have USDC in your perpetuals portfolio to use as margin. You can transfer any existing USDC in your default portfolio to your perpetuals portfolio with the [Move Portfolio Funds](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/portfolios/move-portfolios-funds.md) endpoint.
## Multi-Asset Collateral
To use Bitcoin and Ethereum as collateral for your perpetual futures trades, you can opt-in to the multi-asset collateral feature with the [Opt-In Multi-Asset Collateral](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/opt-in-or-out.md) endpoint.
## Perp Listings, Leverage, & Order Types
We regularly update our perp listings for trading and support up to a max of 10x leverage. You can always see our current listings on the [International Exchange](https://international.coinbase.com/?tab=derivatives).
> [!NOTE]
>
> We support both Market and Limit orders and are actively working on adding more order types.
## Margin Health Management
For each of your [open positions](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/list-perpetuals-positions.md), we provide information to track your current margin and maintenance margin, and understand your liquidation thresholds.
## Trading Fees
You can view your current trading fees on the Coinbase [Advanced Portfolio](https://www.coinbase.com/advanced-portfolio) Page
> [!NOTE]
>
> Currently, we offer low promotional fee rates of 0.00% maker and 0.03% taker.
## Quick Start
Make your first perpetual futures trade with the following steps:
1. Onboard via [Advanced Trade UI](https://www.coinbase.com/advanced-trade/perpetuals/BTC-PERP-INTX).
2. [Transfer Funds](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/portfolios/move-portfolios-funds.md) to your Perpetuals Portfolio.
3. [List Perpetual Futures](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/products/get-product.md) products offered by Coinbase with `product_type` as `future` and `contract_expiry_type` as `perpetual`.
4. Get a summary of your [Perpetuals Portfolio](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/get-perpetuals-portfolio-summary.md)
5. [Create an Order](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/create-order.md) to buy or sell a perpetual futures contract.
6. [List your open positions](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/list-perpetuals-positions.md) and track your margin health.
