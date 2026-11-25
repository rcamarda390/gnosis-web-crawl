---
title: "Advanced Trade WebSocket Authentication: Code samples (cont. 3)"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-authentication
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade WebSocket Authentication: Code samples (cont. 3)."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-authentication.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-authentication-2.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-authentication-4.md
---

# Advanced Trade WebSocket Authentication

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-authentication · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade WebSocket Authentication: Code samples (cont. 3).

## Code samples (cont. 3)

> $nonce = bin2hex(random_bytes(16)); // Generate a 32-character hexadecimal nonce
> $jwtPayload = [
> 'sub' => $keyName,
> 'iss' => 'cdp',
> 'nbf' => $time,
> 'exp' => $time + 120, // Token valid for 120 seconds from now
> ];
> $headers = [
> 'typ' => 'JWT',
> 'alg' => 'ES256',
> 'kid' => $keyName, // Key ID header for JWT
> 'nonce' => $nonce // Nonce included in headers for added security
> ];
> $jwtToken = JWT::encode($jwtPayload, $privateKeyResource, 'ES256', $keyName, $headers);
> return $jwtToken;
> }
> ```
> [tab] Java
>
> 1. Add Java Dependencies to your project's Maven or Gradle configuration:
>
> ```
> nimbus-jose-jwt (version 9.39), bcpkix-jdk18on (version 1.78), and java-dotenv (version 5.2.2)
> ```
>
> 2. Compile your Java application to generates a JWT, for example:
>
> ```
> mvn compile
> ```
>
> 3. Capture and export the JWT output from your Java application to an environment variable:
>
> ```
> export JWT=$(mvn exec:java -Dexec.mainClass=Main)
> ```
>
> > Code Snippet
>
> ```java lines wrap theme={null}
> import com.nimbusds.jose.\*;
> import com.nimbusds.jose.crypto.\*;
> import com.nimbusds.jwt.\*;
> import java.security.interfaces.ECPrivateKey;
> import java.util.Map;
> import java.util.HashMap;
> import java.time.Instant;
> import java.util.Base64;
> import org.bouncycastle.jce.provider.BouncyCastleProvider;
> import org.bouncycastle.openssl.PEMParser;
> import org.bouncycastle.openssl.jcajce.JcaPEMKeyConverter;
> import java.security.spec.PKCS8EncodedKeySpec;
> import java.security.KeyFactory;
> import java.io.StringReader;
> import java.security.PrivateKey;
> import java.security.Security;
> import io.github.cdimascio.dotenv.Dotenv;
>
> public class Main {
> public static void main(String[] args) throws Exception {
> // Register BouncyCastle as a security providerx
> Security.addProvider(new BouncyCastleProvider());
>
> // Load environment variables
> Dotenv dotenv = Dotenv.load();

## Code samples (cont. 4)

> String privateKeyPEM = dotenv.get("PRIVATE_KEY").replace("\\n", "\n");
> String name = dotenv.get("NAME");
>
> // create header object
> Map header = new HashMap<>();
> header.put("alg", "ES256");
> header.put("typ", "JWT");
> header.put("kid", name);
> header.put("nonce", String.valueOf(Instant.now().getEpochSecond()));
>
> // create data object
> Map data = new HashMap<>();
> data.put("iss", "cdp");
> data.put("nbf", Instant.now().getEpochSecond());
> data.put("exp", Instant.now().getEpochSecond() + 120);
> data.put("sub", name);
>
> // Load private key
> PEMParser pemParser = new PEMParser(new StringReader(privateKeyPEM));
> JcaPEMKeyConverter converter = new JcaPEMKeyConverter().setProvider("BC");
> Object object = pemParser.readObject();
> PrivateKey privateKey;
>
> if (object instanceof PrivateKey) {
> privateKey = (PrivateKey) object;
> } else if (object instanceof org.bouncycastle.openssl.PEMKeyPair) {
> privateKey = converter.getPrivateKey(((org.bouncycastle.openssl.PEMKeyPair) object).getPrivateKeyInfo());
> } else {
> throw new Exception("Unexpected private key format");
> }
> pemParser.close();
>
> // Convert to ECPrivateKey
> KeyFactory keyFactory = KeyFactory.getInstance("EC");
> PKCS8EncodedKeySpec keySpec = new PKCS8EncodedKeySpec(privateKey.getEncoded());
> ECPrivateKey ecPrivateKey = (ECPrivateKey) keyFactory.generatePrivate(keySpec);
>
> // create JWT
> JWTClaimsSet.Builder claimsSetBuilder = new JWTClaimsSet.Builder();
> for (Map.Entry entry : data.entrySet()) {
> claimsSetBuilder.claim(entry.getKey(), entry.getValue());
> }
> JWTClaimsSet claimsSet = claimsSetBuilder.build();
>
> JWSHeader jwsHeader = new JWSHeader.Builder(JWSAlgorithm.ES256).customParams(header).build();
> SignedJWT signedJWT = new SignedJWT(jwsHeader, claimsSet);
>
> JWSSigner signer = new ECDSASigner(ecPrivateKey);
> signedJWT.sign(signer);
>
> String sJWT = signedJWT.serialize();
> System.out.println(sJWT);
> }
> }
> ```
> [tab] C++
>
