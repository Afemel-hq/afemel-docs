# GitHub Pages publishing

This documentation package is a MkDocs site. It is separate from the Afemel application and can be hosted on GitHub Pages without deploying the application's Java backend or private files.

## Included files

| Path | Purpose |
|---|---|
| `mkdocs.yml` | Site configuration, theme, and navigation |
| `requirements.txt` | Pinned stable MkDocs dependency |
| `docs/` | Editable specification and local design assets |
| `docs/assets/stylesheets/afemel.css` | Clean responsive documentation styling |
| `.github/workflows/docs.yml` | Pull-request checks and GitHub Pages deployment |
| `scripts/check_docs.py` | Dependency-free local link and structure checks |
| `README.md` | Quick setup and publishing instructions |

The built-in MkDocs theme avoids a paid theme dependency and uses local CSS and system fonts. Search is included. The specification remains ordinary Markdown so a future theme or documentation tool migration is straightforward.

## Local preview

From the extracted `afemel-docs` directory:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/check_docs.py
python -m mkdocs serve
```

The commands above assume macOS or Linux. In Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`. Open the address printed by MkDocs. Stop the development server with Ctrl+C.

To generate a static site:

```sh
python -m mkdocs build --strict
```

Output goes to `site/`. It is generated content and should not be edited or committed as source.

## Publish when ready

1. Create the intended GitHub repository.
2. Copy the contents of `afemel-docs` into its root, including the hidden `.github` directory.
3. Push the source to `main`. If using another default branch, update the workflow filters and conditions.
4. In **Settings > Pages**, select **GitHub Actions** as the publishing source.
5. Run the **Documentation** workflow manually if the initial push preceded Pages configuration.
6. Open the deployment URL shown by the workflow and check navigation, search, images, and mobile layout.

The workflow builds on pull requests but deploys only from `main`. Build and deployment use separate jobs; deployment has the required Pages and identity-token permissions. `configure-pages` supplies the actual base URL, so repository subpaths work without guessing a username or organization. See the official [GitHub custom workflow guide](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).

For a custom domain, follow GitHub's domain setup and repository Pages configuration before changing canonical URLs. Do not add a fictional domain or CNAME file to this package.

## Visibility and maintenance

GitHub Pages is available for public repositories on GitHub Free; private-repository and private-site availability depends on the account and plan. A private repository does not automatically mean a private Pages website. Decide the intended audience before publishing, and keep customer data, secrets, actual plans, and staff contact details out of the docs.

If the full specification should remain internal, use hosting with appropriate access control or publish a reviewed public subset. This package is prepared for deployment but has not been pushed to a repository or published.

Keep dependency upgrades reviewed and rerun `mkdocs build --strict`. Update [decisions](../product/decisions.md), [costs](stack-costs.md), and [acceptance criteria](acceptance.md) as the product changes. MkDocs 1.6.1 is pinned to the verified stable release; reassess compatibility before adopting a later major version.
