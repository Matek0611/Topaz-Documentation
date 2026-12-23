---
description: These modules talk to other programs over a network, secure that traffic and produce random or protected values.
icon: material/shield-lock-outline
tags:
    - Standard Library
    - Core Library
    - Networking
---

# Networking and Security

These modules talk to other programs over a network, secure that traffic and produce random or protected values.

## Reference

| Page | Module | Use it to |
|---|---|---|
| [HTTP client](http-client.md) | `Core.Net` | Send HTTP and HTTPS requests and save a response to a file. |
| [HTTP server](http-server.md) | `Core.HTTP` | Serve a local HTTP or HTTPS endpoint on the loopback address. |
| [TLS](tls.md) | `Core.Net`, `Core.HTTP` | Understand certificates, trust and how an `https://` address is secured. |
| [Random numbers and cryptography](random-and-crypto.md) | `Core.Random`, `Core.Crypto` | Draw repeatable pseudorandom values and compute hashes and keyed digests. |

## Choose a tool

- **Fetch data from a service:** use the [HTTP client](http-client.md).
- **Give a local tool or a test a web endpoint:** use the [HTTP server](http-server.md). It listens on `127.0.0.1` only.
- **Run a larger service:** use the [REST package](../../preinstalled-packages/rest.md) or a reverse proxy in front of the loopback listener.
- **Repeatable random values for tests and simulations:** use `RandomGenerator.New(Seed)`.

:::compatibility
{
  "windows": [
    {"feature": "HTTP and HTTPS client", "support": "full"},
    {"feature": "Loopback HTTP and HTTPS server", "support": "full"}
  ],
  "macos": [
    {"feature": "HTTP and HTTPS client", "support": "full"},
    {"feature": "Loopback HTTP and HTTPS server", "support": "full"}
  ],
  "linux": [
    {"feature": "HTTP and HTTPS client", "support": "full"},
    {"feature": "Loopback HTTP and HTTPS server", "support": "full"}
  ]
}
:::

## See also

- [Platform compatibility of the standard library](../../index.md).
