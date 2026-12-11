# Operations and measures

## Accountable service delivery

The app supports a monitoring service; it cannot replace staffing and follow-through. Each active project needs a primary technician, assigned watcher, operations owner, and escalation contact. Define coverage for staff absence and urgent findings.

Operations owns scheduling, access failures, assignments, and overdue tasks. Technicians own assessment quality, document baselines, review, and technical follow-up. Owners provide decisions and missing documents when requested. Watchers follow capture instructions and report access or sync problems.

## Operational queues

| Queue | Signals | Responsible function |
|---|---|---|
| Visits needing attention | Missed window, denied access, no assignee | Operations |
| Upload recovery | Aging pending upload, repeated failure, incomplete submission | Watcher and operations |
| Review backlog | Ready visits approaching or exceeding configured turnaround | Technician and technical lead |
| Open concerns | Unacknowledged escalation, overdue response, repeat finding | Technician and operations |
| Owner decisions | Pending response and meaningful deadline | Technician |
| Delivery failures | Email rejection or repeated notification failure | Operations |
| Platform health | API errors, failed jobs, quota warnings, backup failure | Engineering |

The server cannot observe a phone that has never connected. Display pending-upload age only from known local-state reports and avoid implying complete live knowledge of every device.

## Proposed metrics

| Measure | Definition |
|---|---|
| Visit completion rate | Completed visits divided by scheduled visits due in the period, with cancellation policy explicit |
| Upload delay | Time from capture to server-confirmed storage; separate offline waiting where measurable |
| Review turnaround | Time from evidence-ready submission to publication |
| Owner update latency | Time from actual site visit to published owner report |
| First-pass evidence sufficiency | Share of submissions reviewed without requests for additional evidence |
| Issue response and resolution time | Track acknowledgment and final reviewed resolution separately |
| Owner effort | Follow-up requests, repeated questions, and satisfaction feedback |
| Cost per monitored project | Allocated infrastructure, field work, and technical review expense |

Do not improve review turnaround statistics by hiding the earlier delay between capture and evidence readiness. Track both. Avoid treating app opens or raw photo counts as sufficient proof of service value.

## Staff guidance

Train watchers on consistent capture angles, source labeling, local-save confirmation, failed-access reporting, and escalation. Provide practical checklists and sample evidence. Train technicians on scope limitations, precise plan references, concise owner communication, and closure evidence.

Operational policies must define review deadlines, working hours, urgent coverage, missed-visit handling, extra-visit charges, retention, and complaints. Do not hardcode deadlines until these policies exist. The owner should receive a credible revised expectation when service falls behind.
