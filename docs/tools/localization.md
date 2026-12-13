---
icon: material/translate
status: new
description: Change the language of interpreter messages and create new translations.
tags:
    - Tools
    - Localization
---

# Localization

The interpreter's own text — error messages, warnings, help, and terminal IDE menus — can be shown in more than one language. This page covers the interpreter. For translating the text of your *own* application, see the [AppKit package](../standard-library/preinstalled-packages/appkit.md) and [Localization](../standard-library/core-library/text-and-encoding/localization.md).

## Choose a language

```powershell
topaz --language=pl script.tpz
```

| Value | Meaning |
|---|---|
| `en` | English. The default. |
| `pl` | Polish. Built in; no file is needed. |
| `auto` | Use the operating system language. |
| A language code such as `de` or `pt-BR` | Load `topaz.<code>.po` from a `lang` folder. |
| A path ending in `.po` | Load that translation file. |

Compare the same error in two languages:

```text
Error TS005: Illegal expression.            (en)
Błąd TS005: Niedozwolone wyrażenie.         (pl)
```

If the requested translation cannot be loaded, the interpreter prints `TL1034: Cannot load the translation file "xx".` and continues in English.

### Where `topaz.<code>.po` is searched

For a language code, the interpreter looks for `topaz.<code>.po` in `lang/` next to the executable, then in `../lang/`. If the full code is not found (`pt-BR`), it retries with the part before the `-` or `_` (`pt`). A value that contains a path separator is not treated as a code; pass a `.po` path instead.

The terminal IDE stores `en`, `pl`, or `auto` in its [settings](terminal-ide.md#settings). A `--language` option overrides the saved value for that run.

## Create a translation

1. Export a template with every message:

    ```powershell
    topaz --export-translations=de.po
    ```

    The file is a standard gettext `.po` file with one entry per message. Each entry has a `msgctxt` key such as `syntax.secIllegalExpression`, the English `msgid`, and an empty `msgstr`. The release also includes `lang/topaz.pot`, a template of the same kind.

2. Fill in `msgstr` for the entries you translate and set `"Language: de\n"` in the header.

    ```text
    msgctxt "syntax.secIllegalExpression"
    msgid "Illegal expression."
    msgstr "Ungültiger Ausdruck."
    ```

3. Run with the file:

    ```powershell
    topaz --language=de.po script.tpz
    ```

    Put the file in `lang/` as `topaz.de.po` to use `--language=de`.

Untranslated entries stay in English. Keep every format placeholder from the original (`%s`, `%d`, `%0.3d`) in the same order; a translation whose placeholders do not match the original is ignored. Entries marked `#, fuzzy` are ignored. Save the file as UTF-8 with or without a byte-order mark.

!!! note "Message codes stay stable"
    Codes such as `TS005` and `TR022` are part of the message. Keep the code when you translate the words so that documentation and tools that refer to codes keep working.

## Related

- [Command-line interpreter](command-line.md) lists `--language`, `--export-translations`, and `--friendly-errors`.
- The [download page](../download.md#translations) lists the languages shipped with the interpreter.
