---
title: "Advanced Trade Go SDK README"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/sdks/advanced-trade/go
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade Go SDK README."
relates_to:
---

# Advanced Trade Go SDK README

> Source: https://docs.cdp.coinbase.com/sdks/advanced-trade/go · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade Go SDK README.

## Overview

The *Advanced Trade Go SDK* is a sample library that demonstrates the structure of a Coinbase Advanced Trade driver for
the REST APIs.

Coinbase Advanced Trade offers a comprehensive API for traders, providing access to real-time market data, order management, and execution. Elevate your trading strategies and develop sophisticated solutions using our powerful tools and features.

## License

The *Advanced Trade Go SDK* sample library is free and open source and released under the Apache License, Version 2.0.

The application and code are only available for demonstration purposes.

## Usage

To use the *Advanced Trade Go SDK*, initialize the Credentials struct and create a new client. The Credentials struct is JSON
enabled. Ensure that Advanced Trade API credentials are stored in a secure manner.

```
credentials := &credentials.Credentials{}
if err := json.Unmarshal([]byte(os.Getenv("ADVANCED_CREDENTIALS")), credentials); err != nil {
    log.Fatalf("unable to deserialize advanced trade credentials JSON: %v", err)
}

httpClient, err := client.DefaultHttpClient()
if err != nil {
    log.Fatalf("unable to load default http client: %v", err)
}

restClient := client.NewRestClient(credentials, httpClient)
```

There are convenience functions to read the credentials as an environment variable (credentials.ReadEnvCredentials) and to deserialize the JSON structure (credentials.UnmarshalCredentials) if pulled from a different source. The JSON format expected by both is:

```
{
  "accessKey": "",
  "privatePemKey": ""
}
```

Coinbase Advanced Trade API credentials can be created in the CDP web portal.

Once the client is initialized, initialize a service to make the desired call. For example, to list portfolios,
create the service, pass in the request object, check for an error, and if nil, process the response.

```
portfoliosService := portfolios.NewPortfoliosService(restClient)

resp, err := portfoliosService.ListPortfolios(context.Background(), &portfolios.ListPortfoliosRequest{})
if err != nil {
    log.Fatalf("error listing portfolios: %v", err)
}

jsonResponse, err := json.MarshalIndent(resp, "", "  ")
if err != nil {
    panic(fmt.Sprintf("error marshaling response to JSON: %v", err))
}

fmt.Println(string(jsonResponse))
```

## Build

To build the sample library, ensure that Go 1.19+ is installed and then run:

```
go build ./...
```

## About

Sample Go SDK for the Coinbase Advanced Trade REST APIs

docs.cdp.coinbase.com/advanced-trade/docs/welcome

### Resources

Readme

Apache-2.0 license

Activity

Custom properties

### Stars

41 stars

### Watchers

4 watching

### Forks

21 forks

Report repository

## Releases

## Packages

## Used by

## Contributors

## Languages
