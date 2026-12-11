# Visits and scheduling

A visit is the unit of field work. It exists before evidence is collected and may finish without a published report if it is cancelled or cannot be completed. Each visit has a stable identity, project, assigned watcher, type, planned window, checklist version, and status history.

## Visit types

| Type | Trigger | Scheduling behavior |
|---|---|---|
| Recurring | Service package rule | Create individual visits inside permitted windows. |
| Additional | Owner request, milestone, concern, or technical follow-up | Operations confirms scope, access, and any charge. |

Owners can request a visit but do not directly assign staff. A request is distinct from a confirmed visit. Store request reason, decision, and any agreed charge separately from construction spending.

Recurring rules should not mean the same weekday and hour every time. Operations can vary timing inside agreed access windows. Exact surprise-visit timing is limited to assigned staff. Some milestones require coordination to observe work before it is covered; support both coordinated and unannounced visits under the site's access arrangements.

Generate visits idempotently so a scheduler retry does not create duplicates. Rescheduling updates history rather than erasing the original plan.

## Visit lifecycle

| State | Entry condition | Next action |
|---|---|---|
| Scheduled | Staff and window assigned | Start capture or record exception. |
| In progress | Watcher starts visit | Capture checklist evidence. |
| Submission pending sync | Watcher submits with files still local | Automatically finish upload. |
| Ready for review | Required evidence is uploaded and validated | Technician begins review. |
| In review | Technician accepts review task | Publish or request additions. |
| Needs additional evidence | Reviewer identifies gaps | Watcher supplies requested evidence. |
| Published | Authorized reviewer publishes report | Owner notified; issues followed up. |
| Unable to complete | Access denied, unsafe access, missing site contact, or similar | Operations resolves and schedules another visit if needed. |
| Cancelled | Explicit cancellation | Retain reason and actor. |

Maintain visit lifecycle, upload state, and report publication state as separate fields; a visit may be in progress while several uploads are already complete.

## Visit log

Record planned and actual times, capture and submission times, watcher, checklist completion, evidence count, access outcome, relevant location readings with accuracy, exceptions, review readiness time, report publication time, and linked issues. An unsuccessful attempt remains visible as an attempt, not a completed monitoring visit.

Checklist prompts should be observable: “Capture the marked wall from both ends” or “Photograph the tape reading at the marked opening.” Allow **Unable to capture** with a reason, subject to reviewer assessment. Watchers must not undertake hazardous access to satisfy a checklist.

The scheduling system proposes reminders and overdue alerts. Operational staff own exceptions; users should not have to discover missed work by repeatedly checking the app.
