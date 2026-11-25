---
title: "Advanced Trade WebSocket Authentication: Code samples (cont. 5)"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-authentication
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade WebSocket Authentication: Code samples (cont. 5)."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-authentication.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-authentication-3.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-authentication-5.md
---

# Advanced Trade WebSocket Authentication

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-authentication · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade WebSocket Authentication: Code samples (cont. 5).

## Code samples (cont. 5)

> 1. Install C++ project dependencies like so:
>
> ```
> apt-get update
> apt-get install libcurlpp-dev libssl-dev
> git clone https://github.com/Thalhammer/jwt-cpp
> cd jwt-cpp
> mkdir build && cd build
> cmake ..
> make
> make install
> ```
>
> 2. After you've saved your code to a file name, for example main.cpp, compile the program:
>
> ```
> g++ main.cpp -o myapp -lcurlpp -lcurl -lssl -lcrypto -I/usr/local/include -L/usr/local/lib -ljwt -std=c++17
> ```
>
> 3. Capture and export the JWT output from your C++ application to an environment variable:
>
> ```
> export JWT=$(./myapp)
> ```
>
> > Code Snippet
>
> ```cpp lines wrap theme={null}
> #include
> #include
> #include
> #include
> #include
> #include
> #include
> #include
> #include
> #include
> #include
>
> std::string create_jwt() {
> // Set request parameters
> std::string key_name = "organizations/{org_id}/apiKeys/{key_id}";
> std::string key_secret = "-----BEGIN EC PRIVATE KEY-----\nYOUR PRIVATE KEY\n-----END EC PRIVATE KEY-----\n";
>
> // Generate a random nonce
> unsigned char nonce_raw[16];
> RAND_bytes(nonce_raw, sizeof(nonce_raw));
> std::string nonce(reinterpret_cast(nonce_raw), sizeof(nonce_raw));
>
> // Create JWT token
> auto token = jwt::create()
> .set_subject(key_name)
> .set_issuer("cdp")
> .set_not_before(std::chrono::system_clock::now())
> .set_expires_at(std::chrono::system_clock::now() + std::chrono::seconds{120})
> .set_header_claim("kid", jwt::claim(key_name))
> .set_header_claim("nonce", jwt::claim(nonce))
> .sign(jwt::algorithm::es256(key_name, key_secret));
>
> return token;
> };
>
> int main() {
> try {
> std::string token = create_jwt();
> std::cout << "Generated JWT Token: " << token << std::endl;
> } catch (const std::exception& e) {
> std::cerr << "Error: " << e.what() << std::endl;
> return 1;
> }
> return 0;
> };
> ```
> [tab] TypeScript
>
> 1. Install the JSON Web Token and TypeScript dependencies:
>
> ```bash theme={null}
> npm install jsonwebtoken

## Code samples (cont. 6)

> npm install @types/jsonwebtoken
> npm install -g typescript
> ```
>
> 2. Create a TypeScript file named main.ts and add the following code:
>
> ```typescript theme={null}
> import \* as jwt from 'jsonwebtoken';
> import \* as crypto from 'crypto';
>
> const keyName = 'organizations/{org_id}/apiKeys/{key_id}';
> const keySecret = `-----BEGIN EC PRIVATE KEY-----
> YOUR PRIVATE KEY
> -----END EC PRIVATE KEY-----`;
> const algorithm = 'ES256';
>
>
> const generateJWT = (): string => {
> const payload = {
> iss: 'cdp',
> nbf: Math.floor(Date.now() / 1000),
> exp: Math.floor(Date.now() / 1000) + 120,
> sub: keyName,
> };
>
> const header = {
> alg: algorithm,
> kid: keyName,
> nonce: crypto.randomBytes(16).toString('hex'),
> };
>
> return jwt.sign(payload, keySecret, { algorithm, header });
> };
>
> const main = () => {
> const token = generateJWT();
> console.log(token);
> };
>
> main();
> ```
>
> 3. Compile the TypeScript file to JavaScript:
>
> ```bash theme={null}
> tsc main.ts
> ```
>
> This will generate a main.js file.
>
> 4. Run the generated JavaScript file:
>
> ```bash theme={null}
> node main.js
> ```
>
> 5. Set the JWT to the output, or export the JWT to the environment with:
>
> ```bash theme={null}
> export JWT=$(node main.js)
> ```
>
> > Code Snippet
>
> ```typescript lines wrap theme={null}
> import \* as jwt from 'jsonwebtoken';
> import \* as crypto from 'crypto';
>
> const keyName = 'organizations/{org_id}/apiKeys/{key_id}';
> const keySecret = `-----BEGIN EC PRIVATE KEY-----
> YOUR PRIVATE KEY
> -----END EC PRIVATE KEY-----`;
> const algorithm = 'ES256';
>
> const generateJWT = (): string => {
> const payload = {
> iss: 'cdp',
> nbf: Math.floor(Date.now() / 1000),
> exp: Math.floor(Date.now() / 1000) + 120,
> sub: keyName,
> };
>
> const header = {
> alg: algorithm,
> kid: keyName,
> nonce: crypto.randomBytes(16).toString('hex'),
> };
>
> return jwt.sign(payload, keySecret, { algorithm, header });
> };
>
> const main = () => {
