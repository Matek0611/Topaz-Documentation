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