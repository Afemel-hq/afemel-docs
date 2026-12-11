# Stack and costs

**Pricing snapshot: 28 November 2026. All amounts are USD, before taxes.** Provider allowances can change. This page separates free software, free hosted allowances, and estimated production budgeting. Official references are listed under [sources](sources.md).

## Application technologies

| Layer | Proposed technology | License or service distinction |
|---|---|---|
| Backend | Java with an appropriate OpenJDK distribution, Spring Boot | No mandatory framework subscription; select distribution terms deliberately. |
| Web | React, TypeScript, Vite | Open-source tools; hosting separate. |
| Mobile | React Native, Expo SDK | Framework free; hosted builds and updates have quotas and paid tiers. |
| API | REST and OpenAPI | Shared contract for web and mobile. |
| Data | PostgreSQL, Spring Data JPA, Flyway Community | Use capabilities available in the selected editions. |
| Phone storage | Expo SQLite, persistent app files, secure credential store | Uses device capacity; encryption needs explicit design. |
| Packaging | Docker-compatible application image | Hosting and optional developer-service subscriptions separate. |

## Low-cost development setup

| Component | Recommendation | Current free allowance or limitation |
|---|---|---|
| Java hosting | Render Free with Docker | Sleeps after 15 idle minutes; provider says not for production. |
| PostgreSQL | Neon Free | 1 GB storage and 100 compute-unit hours per project per month; additional limits apply. |
| Private files | Cloudflare R2 Standard | 10 GB-month storage, 1 million Class A operations, 10 million Class B operations per month; internet egress free. |
| Web hosting | Cloudflare Pages | Static asset requests free; platform and build limits apply. |
| Sign-in | Cognito Lite or Essentials | 10,000 monthly active users for direct or social sign-in; email and SMS separate. |
| Mobile cloud tooling | Expo Free | 15 Android and 15 iOS builds; update allowance for 1,000 monthly active users. |
| Documentation | MkDocs and GitHub Pages | Free Pages hosting on eligible public repositories; account and Actions conditions apply. |

These are allowances, not unlimited capacity or a guarantee of a zero bill. Some services require billing details and charge overages. Configure spend alerts and application quotas; an alert is not necessarily a hard spending cap. Avoid Render's free database for persistent project history because its free database expires after 30 days.

Supabase is an alternative to Neon plus a separate sign-in service. Its free database is 500 MB with 1 GB file storage and possible pausing after low activity. It can still sit behind a Java backend, but does not host the Java server. Use one authoritative access design; do not accidentally bypass backend rules with direct client database access.

## Media economics

R2 Standard storage is currently $0.015 per GB-month beyond the allowance, with request charges beyond included operations. At 100 GB held for the entire month, the storage portion is approximately `(100 - 10) x $0.015 = $1.35`, before rounding effects, request charges, and other services. No internet egress fee does not mean video processing is free.

An illustrative workload of 20 projects, four visits per project per month, and 500 MB per visit adds 40 GB each month. If nothing is removed, 12 months adds approximately 480 GB before derivatives and backups. Retention and capture quality materially affect long-term cost. Thumbnails, efficient playback copies, upload limits, and cleanup reduce waste without discarding required evidence.

## Small launch budget

The following are planning ranges, not provider quotes. Assume roughly 10 to 30 active projects, moderate media use, and a single-region deployment without redundant application servers.

| Category | Monthly planning allowance |
|---|---:|
| Always-on Java backend | $15 to $40 |
| Managed PostgreSQL and recovery allowance | $15 to $40 |
| Storage and file delivery | $5 to $30 |
| Worker and media processing | $0 to $20 |
| Static web hosting | $0 to $10 |
| Email | $0 to $10 |
| Monitoring and logs | $0 to $15 |
| Expo cloud tooling | $0 or $19 plus additional usage |
| Sign-in | Potentially $0 within the selected tier's allowance |

Reserve **$100 to $200 per month** initially, with actual costs potentially lower. Do not add a paid tool simply because an allowance exists in the budget. Backup or processing features may already be included in selected hosting plans. Email, SMS, FX APIs, mapping, analytics, and video services can add usage charges if introduced.

## Distribution and other costs

Apple Developer Program currently costs $99 per year. Google Play registration is $25 once. Budget approximately $10 to $30 annually for an ordinary domain, subject to the exact name and renewal price. Expo Starter is $19 per month plus usage; its $199 Production tier is not automatically required to publish an app.

Engineering labor, phones, mobile data, watcher travel, staff wages, business email seats, payment fees, taxes, and independent operational reviews are excluded. Recording spending alone does not require a payment gateway. AI, SMS, paid maps, and WhatsApp are not required for the initial workflow.

## Upgrade triggers

| Trigger | Action |
|---|---|
| Customer service launch | Move Java backend to always-on paid hosting; verify recovery and alerting. |
| Database nearing storage or compute allowance | Forecast usage and move to an appropriate paid plan. |
| More stored media | Pay R2 usage; revisit retention, request rates, and derivatives. |
| Video processing delays or API contention | Run an appropriately sized separate worker. |
| Build queues slow releases | Consider Expo Starter or local builds. |
| Stronger availability requirements | Add redundancy and revise the budget. |
| Sensitive production records | Confirm access controls, backup recovery, and chosen plan features before collection. |
