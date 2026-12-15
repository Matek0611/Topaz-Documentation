# Topaz Documentation

## Local preview

Install the requirements in your documentation environment. On Windows, the launcher uses `venv` if it contains Zensical. Otherwise it uses the `zensical` command on `PATH`.

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\run-docs.bat
```

Zensical builds the site on startup and rebuilds it when you save a page. The requirements pin Zensical 0.0.58, which fixes false `page does not exist` warnings caused by incomplete file discovery in earlier versions. For the same warning check as CI, run `zensical build --clean --strict` in the documentation environment.

## Standard Library layout

Zensical builds the sidebar from the directories and Markdown files. Put built-in APIs in the matching topic directory under `docs/standard-library/core-library/` and bundled package references under `docs/standard-library/preinstalled-packages/`. Use `index.md` for a section overview when it has one. Adding a page does not require editing `zensical.toml`.

## Tools layout

Put documentation for programs and file formats (interpreter command line, terminal IDE, package manifests, localization, language server, editor extensions) under `docs/tools/`. Verify behavior against the interpreter before documenting it: build or use `release/bin/topaz`, run the example, and record exact output and exit codes.

## Tags and status markers

Every page declares `tags:` in its front matter. Use the canonical names below; do not invent variants such as `COP` or `Build-in Type`.

| Kind | Tags |
|---|---|
| Area | `Language Reference`, `Standard Library`, `Core Library`, `Preinstalled Packages`, `Tools`, `Editor Extensions`, `Releases` |
| Topic | `Lexical Structure`, `Operations`, `Built-in Type`, `Composition-Oriented Programming`, `Concurrency`, `Runtime`, `GUI`, `IO`, `Math`, `Networking`, `RegEx`, `Packages`, `Localization`, and similar short nouns |
| Status | `Planned` (not implemented yet), `Experimental`, `Partial Support`, `Parse-only`, `Deprecated` |

Add a status tag whenever a page documents something that is unfinished, and explain the limit in the page with an admonition (`!!! warning "Not implemented yet"`, `!!! note "Experimental"`). Use `status: new` in the front matter of a newly added page.

## Language Reference layout

Put syntax and type references under `docs/language-reference/`, grouped by topic directory. Keep an `index.md` in each browsable section to introduce its scope and link to the detailed pages; use the adjacent `.pages` file to order pages and topic directories in the sidebar. Add cross-links where a feature spans sections, such as async function declarations and task types. Document platform limits in the relevant API page and summarize only important backend requirements in the compatibility tables. Do not infer platform support from source availability or a successful import.