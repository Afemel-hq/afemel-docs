# Validation status

Checked on 28 November 2026.

## Passed

- All 26 specification pages are present and included once in navigation.
- The source checker resolves all 27 local Markdown links and their referenced headings.
- The architecture SVG parses successfully as XML.
- MkDocs configuration and GitHub Actions workflow parse successfully as YAML.
- The source checker parses successfully as Python.
- Required configuration, assets, workflow, and instructions are present.

## Not completed in the authoring environment

The full `python -m mkdocs build --strict` command could not run because MkDocs was not preinstalled and the workspace could not resolve the package server to install it. A rendered-site visual check therefore remains outstanding. Source checks do not substitute for the actual build.

The included GitHub Actions workflow installs the pinned dependency, runs the source checker, and runs the strict build before deployment. It does not deploy if the build fails. No GitHub repository was created and nothing has been published.

Before first publication, run the local build or workflow and verify the generated site's navigation, search, images, mobile layout, and repository-subpath URLs.
