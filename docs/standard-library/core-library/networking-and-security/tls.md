---
description: Set up encrypted connections and certificates.
tags:
    - Standard Library
    - Core Library
    - Networking
---

# HTTPS, TLS, and OpenSSL

HTTPS is HTTP carried over TLS. **SSL** is an older name commonly used in library and certificate tooling. In Topaz, TLS is selected by an `https://` URL in [Core.Net](http-client.md) or by `Core.HTTP.ListenTls()` on the [loopback server](http-server.md). There is no separate `Core.SSL` module or public TLS socket API.

The current source uses **Schannel** on Windows and dynamically loads **OpenSSL** on macOS and Linux. Installing OpenSSL on Windows is not required for this implementation.

:::compatibility
{
  "Windows": [
    {"feature": "HTTPS client and loopback server", "support": "full", "version": "Schannel"},
    {"feature": "PKCS #12 server credentials", "support": "full", "version": ".pfx or .p12"}
  ],
  "macOS": [
    {"feature": "HTTPS client and loopback server", "support": "full", "version": "OpenSSL runtime required"},
    {"feature": "PKCS #12 server credentials", "support": "no"}
  ],
  "Linux": [
    {"feature": "HTTPS client and loopback server", "support": "full", "version": "OpenSSL runtime required"},
    {"feature": "PKCS #12 server credentials", "support": "no"}
  ]
}
:::

## Verify the remote peer

Client verification is on by default. Windows delegates validation to Schannel. OpenSSL uses its default trust paths. The current OpenSSL integration sets hostname verification for DNS names when the loaded library provides that function. It does not configure IP-address identity checking on that path. Prefer a DNS name in an HTTPS URL and verify certificate behavior on the backend you deploy.

`Core.Net.Verify(Enabled): Boolean` sets a process-wide flag and returns its new state. `Verify(1)` enables verification, while `Verify(0)` disables it for requests made by the process, including background requests. It is not a per-request exception for one development certificate. Leave verification enabled for real traffic. The API does not expose per-request CA, client certificate, or trust-store settings.

If a request returns `'-1'`, read its body slot for the failure message. An unavailable OpenSSL runtime, an untrusted certificate, or a failed handshake can all prevent an HTTP response. Fix the trust or backend configuration rather than silently retrying in plain HTTP.

## Server credentials

`ListenTls(Port, Root, CertFile, KeyFile, KeyPassword)` takes all five arguments. `Port` identifies the loopback destination, and `Root` follows the same static-file rules as `Listen()`.

| Backend | Certificate arguments |
|---|---|
| Windows with PEM | Provide the PEM certificate and a matching unencrypted RSA private key. Set `KeyFile` to `''` when both are in the same file. `KeyPassword` is not used by the PEM reader. |
| Windows with PKCS #12 | Provide a `.pfx` or `.p12` in `CertFile`, pass `''` for `KeyFile`, and supply the archive password in `KeyPassword` if needed. |
| OpenSSL with PEM | Provide the PEM certificate chain and its PEM private key. If `KeyFile` is empty, the key is read from the certificate file. `KeyPassword` can be used with an encrypted PEM key. |
| Self-signed local testing | Pass `''` for all three credential arguments to request a generated self-signed certificate. It is not automatically trusted by clients. Do not use it as an identity for real traffic. |

Keep private keys outside the static-file root and keep passwords out of scripts committed to version control. `ListenTls()` returns `-1` if credentials cannot be loaded or the listener cannot start. A successful call means the listener is ready, not that any particular client will trust its certificate.