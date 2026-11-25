# Advanced Trade API Sandbox
Advanced Trade API offers a static sandbox environment and its use cases are:
\* Users can make API requests to Advanced sandbox API without authentication.
\* Users can make API requests to the sandbox and get the same formatted responses as production.
\* All responses are static and pre-defined.
\* Set custom request header "X-Sandbox:" to trigger pre-defined variance in some endpoints.
## Advanced Trade Sandbox Endpoints
Advanced Trade sandbox endpoint URL: \*\*`https://api-sandbox.coinbase.com/api/v3/brokerage/{resource}`\*\*
> [!NOTE]
>
> Only Accounts and Orders related endpoints are currently available in the sandbox. All responses are mocked but have the same format as production.
## Endpoints
The following table shows available Endpoints.
| API | Method | Resource |
| :- | :- | :- |
| [List Accounts](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/accounts/list-accounts.md) | GET | `/accounts` |
| [Get Account](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/accounts/get-account.md) | GET | `/accounts/{account_id}` |
| [Create Order](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/create-order.md) | POST | `/orders` |
| [Cancel Orders](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/cancel-order.md) | POST | `/orders/batch_cancel` |
| [Edit Order](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/edit-order.md) | POST | `/orders/edit` |
| [Edit Order Preview](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/edit-order-preview.md) | POST | `/orders/edit_preview` |
| [List Orders](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/list-orders.md) | GET | `/orders/historical/batch` |
| [List Fills](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/list-fills.md) | GET | `/orders/historical/fills` |
| [Get Order](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/get-order.md) | GET | `/orders/historical/{order_id}` |
| [Preview Order](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/preview-orders.md) | POST | `/orders/preview` |
| [Close Position](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/close-position.md) | POST | `/orders/close_position` |
| [List Portfolios](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/portfolios/list-portfolios.md) | GET | `/portfolios` |
| [Allocate Portfolio](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/allocate-portfolio.md) | POST | `intx/allocate` |
| [Get Perpetuals Portfolio Summary](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/get-perpetuals-portfolio-summary.md) | GET | `/intx/portfolio/{portfolio_uuid}` |
| [List Perpetuals Positions](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/list-perpetuals-positions.md) | GET | `/intx/positions/{portfolio_uuid}` |
| [Get Perpetuals Position](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/get-perpetuals-position.md) | GET | `/intx/positions/{portfolio_uuid}/{symbol}` |
| [Get Portfolios Balances](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/get-portfolio-balances.md) | GET | `/intx/balances/{portfolio_uuid}` |
| [Opt In or Out of Multi Asset Collateral](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/opt-in-or-out.md) | POST | `/intx/multi_asset_collateral` |
The following table shows Endpoints with available request parameters.
| API | Method | Resource | Request Parameters |
| :- | :- | :- | :- |
| [Get Account](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/accounts/get-account.md) | GET | `/accounts/{account_id}` | \*\*account\_id\*\* retrieved from [List Accounts](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/accounts/list-accounts.md) |
| [Get Order](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/get-order.md) | GET | `/orders/historical/{order_id}` | \*\*order\_id\*\*: retrieved from [List Orders](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/list-orders.md) |
| [List Orders](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/list-orders.md) | GET | `/orders/historical/batch` | \*\*order\_status\*\*: CANCELLED/OPEN |
| [List Portfolios](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/portfolios/list-portfolios.md) | GET | `/portfolios` | \*\*portfolio\_type\*\*: DEFAULT/CONSUMER/INTX |
| [Allocate Portfolio](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/allocate-portfolio.md) | POST | `intx/allocate` | \*\*portfolio\_uuid\*\*: retrieved from [List Portfolios](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/portfolios/list-portfolios.md) |
| [Get Perpetuals Portfolio Summary](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/get-perpetuals-portfolio-summary.md) | GET | `/intx/portfolio/{portfolio_uuid}` | \*\*portfolio\_uuid\*\*: retrieved from [List Portfolios](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/portfolios/list-portfolios.md) |
| [List Perpetuals Positions](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/list-perpetuals-positions.md) | GET | `/intx/positions/{portfolio_uuid}` | \*\*portfolio\_uuid\*\*: retrieved from [List Portfolios](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/portfolios/list-portfolios.md) |
| [Get Perpetuals Position](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/get-perpetuals-position.md) | GET | `/intx/positions/{portfolio_uuid}/{symbol}` | \*\*portfolio\_uuid\*\*: retrieved from [List Portfolios](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/portfolios/list-portfolios.md) \*\*symbol\*\*: e.g. ETH-PERP-INTX |
| [Get Portfolios Balances](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/get-portfolio-balances.md) | GET | `/intx/balances/{portfolio_uuid}` | \*\*portfolio\_uuid\*\*: retrieved from [List Portfolios](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/portfolios/list-portfolios.md) |
| [Opt In or Out of Multi Asset Collateral](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/opt-in-or-out.md) | POST | `/intx/multi_asset_collateral` | \*\*portfolio\_uuid\*\*: retrieved from [List Portfolios](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/portfolios/list-portfolios.md) |
The following table shows available Endpoints returning error responses with required headers.
| API | Method | Resource | Error | Header |
| :- | :- | :- | :- | :- |
| [Create Order](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/create-order.md) | POST | `/orders` | INSUFFICIENT\_FUND | "X-Sandbox: PostOrder\_insufficient\_fund" |
| [Cancel Orders](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/cancel-order.md) | POST | `/orders/batch_cancel` | UNKNOWN\_CANCEL\_ORDER | "X-Sandbox: CancelOrders\_failure" |
| [Edit Order](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/edit-order.md) | POST | `/orders/edit` | ORDER\_NOT\_FOUND | "X-Sandbox: EditOrder\_failure" |
| [Edit Order Preview](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/edit-order-preview.md) | POST | `/orders/edit_preview` | ORDER\_NOT\_FOUND | "X-Sandbox: PreviewEditOrder\_failure" |
| [Preview Order](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/preview-orders.md) | POST | `/orders/preview` | PREVIEW\_INSUFFICIENT\_FUND | "X-Sandbox: PreviewOrder\_insufficient\_fund" |
\*\*See Also:\*\*
\* [REST Endpoints](https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/rest-api.md)
