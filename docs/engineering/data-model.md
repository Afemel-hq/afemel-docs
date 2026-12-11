# Data model

PostgreSQL is the central source of truth. Keep file bytes in private object storage and mobile drafts in local SQLite. The following is a logical schema outline, not a final migration set.

## Core records

| Record | Main relationships and fields |
|---|---|
| User | External identity subject, display name, account status, timezone |
| Project | Name, location, lifecycle, reporting currency, current stage |
| Project membership | Project, user, role, explicit permissions, active interval |
| Staff assignment | Project, watcher or technician, active interval, assignment purpose |
| Project contact | Project, role, contact channels, permitted audiences |
| Visit rule | Project, cadence, permitted windows, next generation cursor |
| Visit request | Project, requester, reason, approval, linked confirmed visit |
| Visit | Project, assigned watcher, type, window, actual times, outcome, version |
| Visit event | Visit, state transition, actor, time, reason |
| Checklist template version | Immutable prompts and evidence requirements |
| Checklist response | Visit, template version, item, response, linked evidence |
| Submission | Visit, immutable submitted snapshot, required evidence set, sync readiness |
| Media asset | Project, visit, source, author, original metadata, review classification |
| File object | Object key, size, type, checksum, processing and quarantine state |
| Upload session | Asset, authorized actor, multipart state, expiry, finalization state |
| Media derivative | Original asset, derivative object, purpose, transformation details |
| Report | Project, visit, current published revision pointer |
| Report revision | Author, reviewer, assessment, summary, limitations, publication state |
| Report evidence | Revision, selected asset, owner caption, ordering |
| Stage assessment | Project, stage, status, report revision, rationale |
| Issue | Project, discovery visit, priority, status, responsible contact |
| Issue event | Assessment or status change with evidence and actor |
| Plan change | Project, request, approvals, affected document versions |
| Document and version | Category, grants, immutable object, baseline status, revision |
| Financial record | Type, category, amount, currency, source, linked commitment or reversal |
| Decision request | Project or report, recipient, prompt, due time, response history |
| Conversation and message | Project, audience, author, attachments, timestamps |
| Notification and outbox | Recipient, event key, channel, delivery state |
| Job | Type, payload reference, retry state, scheduled time, claim lease |
| Audit event | Actor, action, entity, project, timestamp, reason and safe change metadata |

## Integrity rules

- Use foreign keys and ensure a visit, asset, issue, and report reference the same project. Composite constraints or transactional checks should prevent cross-project attachment.
- Use stable opaque IDs. Object keys are storage references, not authorization rules.
- Make client operation IDs unique within their account and operation scope to deduplicate retries.
- Permit one current baseline per logical document and one current published revision per report, updated transactionally.
- Published report revisions and original file versions are immutable. Corrections append revisions or financial adjustments.
- An assignment's end date cannot precede its start date. Historical evidence authorship survives reassignment.
- Store monetary values exactly with a currency code; preserve original amounts and conversion metadata.
- Save event times in UTC and preserve capture timezone information when available. Render in the viewer's timezone with explicit Ghana site context where needed.

## State and permission boundaries

Do not store a single boolean called `approved` for every concern. An asset can be uploaded, quarantined, processed, selected, and published at different times. Store those dimensions separately.

Likewise, authentication roles do not replace project membership and row-level access checks. Internal notes and owner-visible summaries should have separate fields or records so serializers cannot accidentally expose one as the other.

## Migration and indexes

Use Flyway migrations checked into the application repository. Index active project assignments, visits by status and date, issue status, report publication, financial dates, and job scheduling. Add indexes based on measured queries rather than indexing every field. Use paginated queries for galleries, audit history, and portfolios.
