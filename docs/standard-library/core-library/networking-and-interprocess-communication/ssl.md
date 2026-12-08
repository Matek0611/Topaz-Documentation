---
tags:
    - Standard Library
    - Core Library
    - Networking
---

# TLS for HTTP

Use an `https://` URL with [Core.Net](socket.md) for an HTTP client connection over TLS. The interpreter uses the Free Pascal HTTP client with the OpenSSL socket backend. This does not expose a general-purpose TLS API or add HTTPS support to `Core.HTTP.Listen`.

:::compatibility
{
  "Windows": [{"feature": "HTTPS client", "support": "partial", "version": "OpenSSL runtime required"}],
  "macOS": [{"feature": "HTTPS client", "support": "partial", "version": "OpenSSL runtime required"}],
  "Linux": [{"feature": "HTTPS client", "support": "partial", "version": "OpenSSL runtime required"}]
}
:::

The required OpenSSL shared libraries must be available to the running interpreter. The Topaz request API does not expose certificate or trust-store configuration. Verify TLS behavior for your deployed build before relying on it for sensitive data. Treat the transport failure status as a failed request and do not silently retry using plain HTTP.