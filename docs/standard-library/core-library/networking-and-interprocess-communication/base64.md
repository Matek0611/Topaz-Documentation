---
tags:
    - Standard Library
    - Core Library
    - Networking
---

# Base64 and Hex Encoding

`Core.Encoding` provides `Base64Encode`, `Base64Decode`, `HexEncode`, and `HexDecode`. These functions accept and return text. Encoding converts text to UTF-8 bytes before representing it as Base64 or hex. Decoding performs the reverse operation. This is not an arbitrary binary file API.

```topaz
use Core.Encoding(Base64Encode, Base64Decode, HexEncode);

var Encoded := Base64Encode('Topaz');
PrintLine(Encoded);
PrintLine(Base64Decode(Encoded));
PrintLine(HexEncode('Topaz'));
```

The example prints `VG9wYXo=`, then `Topaz`, then `546f70617a`. Use Base64 to carry text through a field that needs ASCII. Base64 is reversible and provides no confidentiality. `Core.Encoding` does not export Base32 or Base85.