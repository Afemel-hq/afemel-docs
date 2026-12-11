# Design principles

## The experience promise

Afemel handles the monitoring coordination. Owners should understand progress and respond to specific decisions without having to manage a stream of uploads, chase staff, or interpret raw construction observations.

Clean design means clear hierarchy, useful information, reliable actions, and honest status. It must not hide a serious issue behind a reassuring visual treatment.

## Proposed visual system

| Element | Initial direction |
|---|---|
| Canvas | Warm near-white background with white content surfaces |
| Text | Dark charcoal; readable secondary text |
| Primary accent | Dark Blue |
| Status | Neutral for routine states; amber for attention; red for urgent concerns |
| Typography | Familiar system sans-serif; comfortable line height |
| Spacing | Consistent 4/8-based spacing, generous separation between topics |
| Photography | Clear thumbnails with date, caption, and report context |
| Actions | One clear primary action per task; secondary actions remain available |

Do not use color alone to communicate status. Pair every status with a label and, where useful, an icon. Keep the app usable with text resizing, keyboard navigation on web, screen readers, and visible focus. Proposed mobile touch targets are at least 44 by 44 logical pixels. These are design targets to verify during implementation.

## Information hierarchy

1. Show what is happening and when the information was collected.
2. Show what Afemel is doing about concerns.
3. Show the owner's next decision, if one is needed.
4. Make evidence and technical detail available on demand.

The owner overview must distinguish **observed site status** from **service status**. A visit under review is not yet a reviewed progress update. Display the last published visit date prominently, with a separate indicator for newer work under review.

## Writing and notifications

Use direct language: “Your site visit is complete. Your technician is reviewing the findings.” Show an expected report date only when a configured commitment supports it. When late, explain the delay and next action; do not keep displaying an expired expectation as if it is current.

Use “Recorded spending” rather than “Verified cost” unless verification occurred. Use “No concerns recorded in this report” rather than suggesting the entire building has been guaranteed safe.

Avoid silent failures, unexplained percentages, autoplaying videos, technical error codes, and upload notifications sent to owners. Preserve context when a user returns to a task.

## Common states

Every screen needs loading, empty, error, offline, and permission-denied behavior. Empty states explain the next step: “Your first report will appear after a technician reviews your visit.” Error states provide a useful retry or support route. A stale cached screen shows its last refresh time instead of appearing live.
