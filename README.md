# Afemel documentation

Product, experience, workflow, and engineering documentation for Afemel, an independent construction monitoring service launching in Ghana.

The specification records the founder's agreed requirements and marks proposed implementation defaults and unresolved business decisions. It does not claim the application has already been built.

## Run locally

Use Python 3.12 or a compatible supported Python installation. From this directory:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m mkdocs serve
```

Open the local address printed by MkDocs, normally `http://127.0.0.1:8000`.

## Validate and build

```sh
python scripts/check_docs.py
python -m mkdocs build --strict
```

The first command checks local page links, navigation coverage, and required project files without third-party dependencies. The second performs the actual MkDocs build and writes the generated site to `site/`.

## Publish later on GitHub Pages

1. Create a GitHub repository and put the **contents of this directory at its root**, including `.github/workflows/docs.yml`.
2. Use `main` as the default branch, or update the workflow's branch filters.
3. In repository **Settings > Pages**, select **GitHub Actions** as the source.
4. Push to `main`, or manually run **Documentation** from the Actions tab.

Pull requests validate and build only. Deployment runs on `main` after a successful build. The workflow derives the correct site URL from GitHub Pages, including a repository subpath; no invented account URL is embedded in the configuration.

The documentation site contains design specifications, not customer data. A Pages site may be public even when repository access is restricted. Review intended visibility before publishing. See [the publishing guide](docs/delivery/publishing.md).

## Editing

- Edit Markdown under `docs/` and add new pages to `mkdocs.yml`.
- Keep settled requirements separate from proposals in `docs/product/decisions.md`.
- Recheck provider quotas and prices before a deployment decision.
- Do not add customer plans, contacts, receipts, credentials, or real site evidence.
- The site uses MkDocs' built-in theme, local CSS, and system fonts. No paid theme, analytics account, diagram CDN, or external font service is required.

Afemel content is proprietary unless Afemel chooses a license. Dependencies retain their own licenses.
