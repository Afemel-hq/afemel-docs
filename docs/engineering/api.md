# API contract outline

Use versioned REST endpoints under `/api/v1` with an OpenAPI specification maintained alongside the backend. This page defines responsibilities and examples; it is not a complete generated contract.

## Resource groups

| Endpoint outline | Purpose | Access boundary |
|---|---|---|
| `GET /me` | Identity and available workspaces | Authenticated account |
| `GET /projects` | Accessible project summaries | Filter by membership or admin capability |
| `GET /projects/{id}/overview` | Role-appropriate overview | No unpublished owner evidence |
| `POST /projects/{id}/memberships` | Invite or change membership | Authorized admin |
| `GET /projects/{id}/visits` | Visit log | Role-filtered fields and records |
| `POST /projects/{id}/visit-requests` | Request additional monitoring | Owner or authorized staff |
| `POST /projects/{id}/visits` | Schedule a confirmed visit | Operations permission |
| `PATCH /visits/{id}/checklist` | Save checklist responses | Assigned collector, expected version |
| `POST /visits/{id}/upload-intents` | Authorize evidence transfer | Current assignment and visit scope |
| `POST /uploads/{id}/complete` | Finalize and verify uploaded bytes | Original intent and current access |
| `POST /visits/{id}/submissions` | Submit a snapshot for review | Assigned collector |
| `POST /visits/{id}/evidence-requests` | Request additions | Assigned reviewer |
| `POST /visits/{id}/report-revisions` | Draft assessment | Assigned technician |
| `POST /report-revisions/{id}/publish` | Publish a reviewed revision | Reviewer capability |
| `GET /projects/{id}/media` | Authorized gallery | Published selection for owners |
| `POST /files/{id}/download-authorizations` | Issue short-lived access | Current record permission |
| `GET, POST /projects/{id}/issues` | Track issues | Owner-visible or staff-scoped representation |
| `GET, POST /projects/{id}/documents` | Document records and uploads | Category and audience permissions |
| `GET, POST /projects/{id}/financial-records` | Spending records | Owner or finance permission |
| `POST /financial-records/{id}/adjustments` | Correct without losing history | Authorized editor with reason |
| `GET, POST /projects/{id}/messages` | Contextual communication | Conversation audience |
| `POST /decision-requests/{id}/responses` | Record owner response | Designated respondent |
| `GET /admin/operations` | Exceptions and workload | Admin operations capability |

## Contract conventions

Use ISO 8601 timestamps and opaque IDs. Return paginated lists with a stable cursor. Every mutating endpoint declares accepted state transitions, required capability, idempotency behavior, and validation rules.

Use `Idempotency-Key` for creation and submission operations. Persist the result keyed by actor and operation; reject reuse with a different body. Optimistic concurrency uses an expected version or `If-Match`. Return `409 Conflict` for stale state with a safe refresh instruction.

Example visit submission:

```json
{
  "clientSubmissionId": "a6e2567b-e9cb-4d28-bde0-bdf045bad609",
  "expectedVisitVersion": 7,
  "checklistVersionId": "checklist_version_example",
  "assetIds": ["asset_example_1", "asset_example_2"],
  "note": "Requested exterior views captured. Roof access unavailable."
}
```

If an asset is still local, the mobile app retains the submission intent and syncs metadata safely; the visit cannot become ready for review until all required uploads are verified. An accepted server submission may return `submission_pending_sync` if registered assets remain incomplete.

## Security and errors

Validate identity tokens, issuer, audience, and expiry. Server-side membership and resource permissions are checked for every action. Use distinct response models for owner, watcher, and reviewer views; do not serialize full database entities and hide fields in JavaScript.

Return structured errors with a stable code, readable message, request ID, and field errors where appropriate. Never reveal object keys, private record existence, stack traces, or another project's contacts. Protect upload endpoints with rate, file-count, size, and quota limits.

For publication, the server validates evidence ownership, processing status, document references, and reviewer permission inside the authoritative workflow. The mobile or web client's Publish button is not the security boundary.
