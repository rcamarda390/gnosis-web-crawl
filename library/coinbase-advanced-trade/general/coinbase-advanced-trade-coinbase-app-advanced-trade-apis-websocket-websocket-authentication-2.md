---
title: "Advanced Trade WebSocket Authentication: Code samples (cont. 1)"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-authentication
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade WebSocket Authentication: Code samples (cont. 1)."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-authentication.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-authentication-3.md
---

# Advanced Trade WebSocket Authentication

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-authentication · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade WebSocket Authentication: Code samples (cont. 1).

## Code samples (cont. 1)

> if __name__ == "__main__":
> main()
>
> ```
> [tab] Go
>
> 1. Create a new directory and generate a Go file called main.go.
> 2. Paste the Go snippet below into main.go.
> 3. Run go mod init jwt-generator and go mod tidy to generate go.mod and go.sum and manage your dependencies.
> 4. In the console, run: go run main.go.
> 5. Set your JWT with that output, or export the JWT to environment with export JWT=$(node main.go).
>
> ```go lines wrap theme={null}
> package main
>
> import (
> "crypto/rand"
> "crypto/x509"
> "encoding/pem"
> "fmt"
> "math"
> "math/big"
> "time"
>
> log "github.com/sirupsen/logrus"
> "gopkg.in/go-jose/go-jose.v2"
> "gopkg.in/go-jose/go-jose.v2/jwt"
> )
>
> const (
> keyName = "organizations/{org_id}/apiKeys/{key_id}"
> keySecret = "-----BEGIN EC PRIVATE KEY-----\nYOUR PRIVATE KEY\n-----END EC PRIVATE KEY-----\n"
> )
>
> type APIKeyClaims struct {
> \*jwt.Claims
> }
>
> func buildJWT() (string, error) {
> block, _ := pem.Decode([]byte(keySecret))
> if block == nil {
> return "", fmt.Errorf("jwt: Could not decode private key")
> }
>
> key, err := x509.ParseECPrivateKey(block.Bytes)
> if err != nil {
> return "", fmt.Errorf("jwt: %w", err)
> }
>
> sig, err := jose.NewSigner(
> jose.SigningKey{Algorithm: jose.ES256, Key: key},
> (&jose.SignerOptions{NonceSource: nonceSource{}}).WithType("JWT").WithHeader("kid", keyName),
> )
> if err != nil {
> return "", fmt.Errorf("jwt: %w", err)
> }
>
> cl := &APIKeyClaims{
> Claims: &jwt.Claims{
> Subject: keyName,
> Issuer: "cdp",
> NotBefore: jwt.NewNumericDate(time.Now()),
> Expiry: jwt.NewNumericDate(time.Now().Add(2 \* time.Minute)),
> },
> }
> jwtString, err := jwt.Signed(sig).Claims(cl).CompactSerialize()
> if err != nil {
> return "", fmt.Errorf("jwt: %w", err)
> }
> return jwtString, nil
> }
>
> var max = big.NewInt(math.MaxInt64)
>
> type nonceSource struct{}
>
> func (n nonceSource) Nonce() (string, error) {
> r, err := rand.Int(rand.Reader, max)
> if err != nil {
> return "", err
> }

## Code samples (cont. 2)

> return r.String(), nil
> }
>
> func main() {
> jwt, err := buildJWT()
>
> if err != nil {
> log.Errorf("error building jwt: %v", err)
> }
> fmt.Println("export JWT=" + jwt)
> }
> ```
> [tab] JavaScript
>
> 1. Install jsonwebtoken.
> ```
> npm install jsonwebtoken
> ```
> 2. In the console, run: node main.js (or whatever your file name is).
> 3. Set JWT to that output, or export the JWT to environment with export JWT=$(node main.js).
>
> ```javascript lines wrap theme={null}
> const { sign } = require('jsonwebtoken');
> const crypto = require('crypto');
>
> const key_name = 'organizations/{org_id}/apiKeys/{key_id}';
> const key_secret = '-----BEGIN EC PRIVATE KEY-----\nYOUR PRIVATE KEY\n-----END EC PRIVATE KEY-----\n';
>
> const algorithm = 'ES256';
>
> const token = sign(
> {
> iss: 'cdp',
> nbf: Math.floor(Date.now() / 1000),
> exp: Math.floor(Date.now() / 1000) + 120,
> sub: key_name,
> },
> key_secret,
> {
> algorithm,
> header: {
> kid: key_name,
> nonce: crypto.randomBytes(16).toString('hex'),
> },
> }
> );
> console.log('export JWT=' + token);
> ```
> [tab] PHP
>
> 1. Add PHP dependencies with Composer (for JWT and environment variable management):
>
> ```
> composer require firebase/php-jwt
> composer require vlucas/phpdotenv
> ```
>
> 2. Run generate_jwt.php (or a filename of your choice).
>
> 3. Output the JWT to the command line and use a shell script to export it:
>
> ```
> export JWT=$(php generate_jwt.php)
> ```
>
> > Code Snippet
>
> ```php lines wrap theme={null}
> php
 require 'vendor/autoload.php';
> use Firebase\JWT\JWT;
> use \Dotenv\Dotenv;
>
> // Load environment variables
> $dotenv = Dotenv::createImmutable(__DIR__);
> $dotenv->load();
>
> function buildJwt() {
> $keyName = $_ENV['NAME'];
> $keySecret = str_replace('\\n', "\n", $_ENV['PRIVATE_KEY']);
>
> $privateKeyResource = openssl_pkey_get_private($keySecret);
> if (!$privateKeyResource) {
> throw new Exception('Private key is not valid');
> }
> $time = time();
