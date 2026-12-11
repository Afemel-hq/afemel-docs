# Architecture

## Proposed application structure

Use one Java Spring Boot backend with modules for identity and access, projects, scheduling, visits, media, reports, issues, documents, finances, and notifications. This keeps deployment and transactions manageable while preserving clear boundaries. Separate services are unnecessary for the initial scale.

![Proposed application architecture showing mobile and web clients connecting to an API, with separate database, private files, and authentication services](../assets/architecture.svg)

| Component | Responsibility |
|---|---|
| React Native and Expo app | Android and iOS interfaces, camera, local SQLite, file queue, background transfer integration |
| React TypeScript web app | Owner dashboard and staff review tools; responsive browser UI |
| Spring Boot API | Authoritative business rules, access checks, transactions, upload authorization |
| PostgreSQL | Project records, relationships, state, jobs, financial records, audit history |
| Private R2 object storage | Originals, previews, plan files, report attachments, controlled exports |
| Managed identity provider | Credentials, account recovery, MFA, identity tokens |
| Background worker | Media processing, notifications, cleanup, recurring visit creation |

The two frontends share a REST API and reusable TypeScript models or generated API clients. Share validation and business-independent utilities where useful; do not require identical desktop and mobile components.

## Media path

1. The client asks the API to create an upload intent for an authorized visit.
2. The API checks assignment, file limits, and intended purpose, then issues temporary upload instructions for a server-selected object key.
3. The client transfers bytes directly to private object storage, using multipart upload for large media.
4. The client finalizes the upload through the API.
5. The API verifies object existence, size, and integrity through the supported storage mechanism, then schedules processing.
6. Authorized review and publication determine owner visibility.

Never trust a client-submitted arbitrary bucket key or a claim that upload succeeded. Do not route all video bytes through the API process. Validate R2's specific S3-compatible operations in the prototype instead of assuming every AWS feature is identical. See the official [S3 compatibility reference](https://developers.cloudflare.com/r2/api/s3/api/).

## Jobs and publication

Use a PostgreSQL job table and transactional outbox initially. Workers claim jobs safely, retry transient failures, and retain a failed-job state for operations. Use idempotent handlers for recurring scheduling, thumbnails, and notification delivery.

Lightweight jobs may share the backend deployment during development. Production processing must be durable, observable, and isolated from request handling where resource usage warrants a separate worker. A sleeping free web service must not be the only scheduler.

## Environments and observability

Separate development, staging, and production secrets, databases, and storage namespaces. Use synthetic examples outside production. Structured logs should include request and job IDs but omit tokens, signed URLs, private financial detail, and raw document contents.

Monitor API errors, database usage, pending jobs, upload ages, processing failures, and report turnaround. Preserve operational state in durable storage, never only on a container's local disk.
