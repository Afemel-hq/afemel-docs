# Contacts and notifications

## People directory

Maintain project-specific contacts for the assigned technician, watcher, Afemel support, foreman, principal architect, and approved site access contacts. External contacts do not receive application accounts by default.

Owners can see their team and approved external contacts. Watcher profiles may be visible to owners without exposing a direct phone number. The preferred owner communication route is the technician or Afemel support. Watchers receive only operational contacts, and technicians receive relevant project contacts under permission rules.

Contact records should separate name, role, approved channels, audience, and contact consent or source where appropriate. Removing someone from the directory does not erase their historical attribution in reports.

## Project communication

Proposed first release: a simple owner conversation with technician and operations, plus report-linked questions and decision requests. Keep watcher coordination in a staff-only thread. Do not build a general-purpose social messaging system.

A decision request identifies the question, required respondent, context, any agreed deadline, answer, and follow-up. Distinguish **Responded** from **Implemented**. Record an external conversation as a staff note with source and date rather than making it appear to be an authenticated owner response.

## Notification policy

| Event | Owner | Watcher | Technician and operations |
|---|---|---|---|
| Visit assigned or rescheduled | Appropriate service summary | Assignment alert | Operational update |
| Individual file uploaded | No | Queue state only | No routine alert |
| Visit ready for review | Service status only | Submission confirmation | Review task |
| Additional evidence requested | Usually no | Action request | Tracked follow-up |
| Report published or materially amended | In-app and email | Relevant feedback | Publication record |
| Owner decision required | Clear action request | No | Tracked response |
| Urgent reviewed concern | Authorized escalation | Relevant instructions | Escalation and acknowledgment |
| Aging upload or missed visit | Only if service delivery is affected | Recovery prompt | Exception queue |

Support notification preferences and recipient timezones for routine alerts. Urgent escalation follows the service policy. Avoid exposing sensitive findings in lock-screen text or email subjects. Link notifications to the authenticated app rather than attaching private plans or raw media.

## Trust and scam prevention

Use verified staff profiles, a stable support route, clear official payment instructions, and a suspicious-request reporting action. Do not display fabricated verification badges. Contact filtering is one control, not a promise that scams are impossible.

Notification jobs use deduplication keys and delivery status. Email failure does not unpublish the report; retain it in the in-app inbox and surface persistent delivery failures to operations.
