# Review and publication

**Owners see Afemel site evidence only after technician review and explicit publication.** Upload completion does not grant owner visibility. Before publication, the owner may see an appropriate service status such as **Review in progress**, with no raw notes, findings, or thumbnails.

## Review sequence

1. Confirm the evidence is complete enough for the stated review scope.
2. Identify the relevant plan versions, previous reports, and outstanding issues.
3. Compare observations with those references and record limitations.
4. Request missing evidence or specialist assessment where needed.
5. Draft the owner summary, stage changes, issues, and decisions.
6. Select the evidence to publish and preview the owner view.
7. Publish an immutable report revision and notify the owner.

Only an assigned, authorized reviewer may publish. Administrative permissions alone are insufficient. The first release does not require a second reviewer for every report; an independent second review can be configured later for defined high-risk findings.

## Published report structure

| Section | Required content |
|---|---|
| Identification | Project, visit date, report revision, author, publisher, publication time |
| Summary | Recent progress and current work in plain language |
| Assessment | Findings linked to evidence and document revisions |
| Progress | Stage status and rationale; no unsupported overall percentage |
| Concerns | Open issues, priority, follow-up owner, and next action |
| Owner decisions | Specific question, options or requested information, due date if agreed |
| Evidence | Reviewed photos, videos, captions, and relevant measurements |
| Limitations | Missing access, documents, evidence, or assessment scope |
| Next step | Follow-up actions and next visit or update expectations |

Publication is an atomic database operation for the report revision and its evidence selections. Create notification jobs in the same transaction using an outbox, then deliver them asynchronously. Do not publish half a report or send a notification linking to an unpublished record.

## Additional evidence and amendments

Requests identify the missing item and explain the capture needed. Supplemental evidence keeps its actual capture date; never backdate it to the original visit. A separate return to site is logged as a linked follow-up visit when it represents new field work.

After publication, corrections create a new report revision with a reason. Preserve the original and show the current revision clearly. Removing sensitive content may require withdrawing a revision; retain a restricted audit record and explain owner-facing correction history without republishing the sensitive content.

## Urgent findings

A watcher flags an urgent observation to the technician and operations through a dedicated escalation. Qualified staff assess and contact the owner through an authorized channel when necessary; do not wait for a polished routine report. Any owner-facing finding or evidence still receives technician review. Track acknowledgment, escalation attempts, and the formal report that follows. Exact response times and after-hours coverage remain a business decision.
