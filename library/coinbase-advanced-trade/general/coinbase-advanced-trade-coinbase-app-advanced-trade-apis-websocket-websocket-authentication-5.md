---
title: "Advanced Trade WebSocket Authentication: Code samples (cont. 7)"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-authentication
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade WebSocket Authentication: Code samples (cont. 7)."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-authentication.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-authentication-4.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-authentication-6.md
---

# Advanced Trade WebSocket Authentication

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-authentication · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade WebSocket Authentication: Code samples (cont. 7).

## Code samples (cont. 7)

> const token = generateJWT();
> console.log(token);
> };
>
> main();
> ```
> [tab] C#
>
> 1. Create a new console project by running the following command:
>
> ```
> dotnet new console
> ```
>
> 2. Open the Program.cs file in a text editor or IDE (e.g., Visual Studio Code, Visual Studio, or any text editor). Replace the contents of Program.cs with the provided bellow in the Code Snippet.
>
> 3. Install C# project dependencies like so:
>
> ```
> dotnet add package Microsoft.IdentityModel.Tokens
> dotnet add package System.IdentityModel.Tokens.Jwt
> dotnet add package Jose-JWT
> ```
>
> 4. Build the project by running the following command:
>
> ```
> dotnet build
> ```
>
> 5. Run the project by running the following command:
>
> ```
> dotnet run
> ```
>
> > Code Snippet
>
> ```dotnet lines wrap theme={null}
> // Environment is .NET 6.0 C#
>
> using Microsoft.IdentityModel.Tokens;
> using System.IdentityModel.Tokens.Jwt;
> using System.Security.Claims;
> using System.Security.Cryptography;
> using Jose;
>
> namespace JwtTest {
> internal class Program {
>
> static Random random = new Random();
>
> static void Main(string[] args) {
>
> string name = "organizations/{org_id}/apiKeys/{key_id}";
> string cbPrivateKey = "-----BEGIN EC PRIVATE KEY-----\nYOUR PRIVATE KEY\n-----END EC PRIVATE KEY-----\n";
>
> string key = parseKey(cbPrivateKey);
> string token = generateToken(name, key);
>
> Console.WriteLine($"Token is valid? {isTokenValid(token, name, key)}");
>
> }
>
>
> static string generateToken(string name, string secret) {
> var privateKeyBytes = Convert.FromBase64String(secret); // Assuming PEM is base64 encoded
> using var key = ECDsa.Create();
> key.ImportECPrivateKey(privateKeyBytes, out _);
>
> var payload = new Dictionary
> {
> { "sub", name },
> { "iss", "coinbase-cloud" },
> { "nbf", Convert.ToInt64((DateTime.UtcNow - new DateTime(1970, 1, 1, 0, 0, 0, DateTimeKind.Utc)).TotalSeconds) },

## Code samples (cont. 8)

> { "exp", Convert.ToInt64((DateTime.UtcNow.AddMinutes(1) - new DateTime(1970, 1, 1, 0, 0, 0, DateTimeKind.Utc)).TotalSeconds) },
> };
>
> var extraHeaders = new Dictionary
> {
> { "kid", name },
> // add nonce to prevent replay attacks with a random 10 digit number
> { "nonce", randomHex(10) },
> { "typ", "JWT"}
> };
>
> var encodedToken = JWT.Encode(payload, key, JwsAlgorithm.ES256, extraHeaders);
>
> // print token
> Console.WriteLine(encodedToken);
> return encodedToken;
> }
>
> static bool isTokenValid(string token, string tokenId, string secret) {
> if (token == null)
> return false;
>
> var key = ECDsa.Create();
> key?.ImportECPrivateKey(Convert.FromBase64String(secret), out _);
>
> var securityKey = new ECDsaSecurityKey(key) { KeyId = tokenId };
>
> try {
> var tokenHandler = new JwtSecurityTokenHandler();
> tokenHandler.ValidateToken(token, new TokenValidationParameters {
> ValidateIssuerSigningKey = true,
> IssuerSigningKey = securityKey,
> ValidateIssuer = false,
> ValidateAudience = false,
> ClockSkew = TimeSpan.Zero
> }, out var validatedToken);
>
> return true;
> } catch {
> return false;
> }
> }
>
> static string parseKey(string key) {
> List keyLines = new List();
> keyLines.AddRange(key.Split('\n', StringSplitOptions.RemoveEmptyEntries));
>
> keyLines.RemoveAt(0);
> keyLines.RemoveAt(keyLines.Count - 1);
>
> return String.Join("", keyLines);
> }
>
>
> static string randomHex(int digits) {
> byte[] buffer = new byte[digits / 2];
> random.NextBytes(buffer);
> string result = String.Concat(buffer.Select(x => x.ToString("X2")).ToArray());
> if (digits % 2 == 0)
> return result;
> return result + random.Next(16).ToString("X");
> }
>
> }
> }
> ```
> [tab] Ruby
>
> 1. Install dependencies JWT and OpenSSL.
>
> ```
> gem install JWT
> gem install OpenSSL
> ```
>
> 2. In the console, run: ruby main.rb (or whatever your file name is).
>
> 3. Set the JWT to that output, or export the JWT to the environment with export JWT=$(ruby main.rb).
>
