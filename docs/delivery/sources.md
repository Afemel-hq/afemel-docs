# Sources

The founder discussion establishes the product requirements. The following official references support the proposed technical capabilities and dated pricing snapshot. Reviewed **28 November 2026**. Recheck them before procurement or implementation; estimates in this specification remain estimates.

## Application technologies

- [Spring Boot system requirements](https://docs.spring.io/spring-boot/system-requirements.html) - select a supported Java and Spring Boot combination at implementation time.
- [PostgreSQL tutorial](https://www.postgresql.org/docs/current/tutorial.html) - relational records, foreign keys, and transactions.
- [Expo local data storage](https://docs.expo.dev/develop/user-interface/store-data/) - local database and file storage options.
- [Expo FileSystem](https://docs.expo.dev/versions/latest/sdk/filesystem/) - device file handling; persistence and transfer behavior require deliberate implementation.
- [Expo background tasks](https://docs.expo.dev/versions/latest/sdk/background-task/) - operating-system scheduling and termination limits.
- [Expo development builds](https://docs.expo.dev/develop/development-builds/introduction/) - native libraries and configuration beyond Expo Go.
- [Cloudflare R2 S3 API compatibility](https://developers.cloudflare.com/r2/api/s3/api/) - verify required object and multipart operations.

## Providers and pricing

- [Neon pricing](https://neon.com/pricing) - free PostgreSQL quotas and paid usage model.
- [Render free services](https://render.com/docs/free) - sleeping web services, free database expiry, and development-use limitations.
- [Render pricing](https://render.com/pricing) - choose a paid production instance after measuring resource needs.
- [Cloudflare R2 pricing](https://developers.cloudflare.com/r2/pricing/) - storage and request allowances, paid usage, and egress policy.
- [Cloudflare Pages pricing](https://developers.cloudflare.com/pages/functions/pricing/) - static requests and function usage distinction.
- [Amazon Cognito pricing](https://aws.amazon.com/cognito/pricing/) - tier-specific active-user allowances; separate email and SMS costs.
- [Expo services pricing](https://expo.dev/pricing.md) - framework versus hosted service costs and build/update limits.
- [Supabase pricing](https://supabase.com/pricing) and [free project pausing](https://supabase.com/docs/guides/platform/free-project-pausing) - alternative database and authentication service.
- [Apple enrollment](https://developer.apple.com/help/account/membership/program-enrollment/) - annual developer program fee.
- [Google Play Console setup](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) - registration fee and account setup.

## Documentation and deployment

- [MkDocs release notes](https://www.mkdocs.org/about/release-notes/) and [MkDocs 1.6.1 on PyPI](https://pypi.org/project/mkdocs/1.6.1/) - pinned stable version.
- [MkDocs deployment guide](https://www.mkdocs.org/user-guide/deploying-your-docs/) - static output and publishing options.
- [GitHub Pages custom workflows](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages) - artifact-based deployment, permissions, and environment.
- [GitHub Pages publishing source](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) - select GitHub Actions in repository settings.

No legal compliance determination, structural certification standard, or country-specific professional licensing conclusion is established by these technical references. Afemel must separately settle its service boundaries and applicable operating obligations before launch.
