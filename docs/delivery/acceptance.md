# Acceptance criteria

These are release checks for the proposed application. They are not a statement that implementation has passed them. Verify against staging with synthetic projects, then perform controlled field validation.

## Owner experience

- An owner with one project lands on its overview; multiple projects have a clear switcher.
- The overview identifies the latest reviewed visit date and distinguishes newer work under review.
- Published updates answer what happened, what needs attention, and what Afemel will do next.
- No owner API, gallery, thumbnail, notification, or export reveals unpublished Afemel evidence.
- Decisions have a clear action and recorded response; ordinary uploads do not generate owner alerts.
- Media does not autoplay; mobile screens remain usable with larger text and weak connections.

## Field capture and upload

- Captured files and notes survive app restart and ordinary device reboot after a confirmed local save.
- Loss of connectivity pauses transfer and does not discard evidence.
- Restored connectivity triggers eligible automatic retry; reopening the app resumes pending work.
- Native background behavior is tested on actual Android and iOS devices, including force-quit limits.
- Interrupted large-video transfers resume without creating duplicate evidence.
- Expired upload URLs and sessions recover safely or explain a specific required action.
- Low storage produces a clear warning before a false save acknowledgment.
- A pending upload is never displayed as server-confirmed storage.
- Submitted visits become ready for review only when required evidence has been verified.
- Account switching and revocation do not upload old evidence under another user's identity.

## Access and privacy

- A watcher cannot retrieve owner contact details, financial records, or unrestricted documents by guessing URLs or calling the API directly.
- Staff see only assigned projects unless they hold the required administrative capability.
- Former assignments lose new access, including upload and download authorization.
- Drawing extracts and previews do not reveal fields omitted from the watcher view.
- Admins without reviewer permission cannot publish technical reports.
- Personal documents and financial administration require explicit grants.

## Visits and reports

- Recurring scheduler retries create one visit per intended occurrence.
- An unsuccessful site attempt remains distinct from a completed visit.
- Supplemental evidence retains actual capture times and source.
- Publication creates a consistent report revision and reviewed media selection.
- Publication retries do not create duplicate reports or notifications.
- Corrections preserve previous report revisions and drawing references.
- An urgent concern can be escalated to staff before routine report completion, with acknowledgment history.
- An issue discovered in one visit can be reviewed and resolved in a later visit.

## Documents and finances

- New drawing uploads do not silently replace the current approved baseline.
- A report still opens the drawing revision originally used after later revisions exist.
- A GHS 20,000 commitment with GHS 5,000 paid shows GHS 5,000 paid and GHS 15,000 outstanding.
- Unlike currencies are not added without a documented conversion method.
- Financial corrections retain actor, reason, original value, and adjustment linkage.
- Owner-provided information is not presented as Afemel-verified automatically.

## Operations and recovery

- Failed uploads, missed visits, overdue reviews, and undelivered notifications appear in an accountable queue.
- A restore drill recovers a database and its referenced sample objects within the approved recovery objectives.
- Staging has no production secrets or real customer files.
- Provider quota and cost alerts are configured and a named person receives them.
- Monitoring can end or pause without deleting historical reports or silently closing issues.
- The app-store builds and responsive web interface pass the same permission scenarios.
