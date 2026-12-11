# Decisions and assumptions

## Agreed requirements

| ID | Decision |
|---|---|
| D01 | Launch in Ghana for owners in the diaspora. |
| D02 | Provide Android, iOS, and web experiences. |
| D03 | Support owners, watchers, technicians, and admins. |
| D04 | Combine recurring visits with additional visits; avoid a predictable site routine. |
| D05 | Owner access to Afemel site evidence follows technician review. |
| D06 | Automatically upload locally saved evidence when connectivity and the operating system permit. |
| D07 | Organize reports by visits, with traceable evidence and persistent issues. |
| D08 | Record finances without transferring money. |
| D09 | Restrict watcher financial, owner contact, and document access. |
| D10 | Keep the experience clean, calm, and focused on reducing owner coordination work. |
| D11 | Maintain this specification with MkDocs for later GitHub Pages hosting. |

## Proposed implementation defaults

| ID | Proposal | Reason |
|---|---|---|
| P01 | Java Spring Boot API, React web, React Native Expo mobile | Matches the preferred languages and platform needs. |
| P02 | PostgreSQL plus private R2 file storage | Relational records and economical media delivery. |
| P03 | Neon and Cloudflare free tiers during development | Reduces initial infrastructure expense. |
| P04 | Cognito for managed sign-in | Avoids implementing credential management. |
| P05 | Admin-created projects and invitations initially | Keeps setup controlled during a small launch. |
| P06 | Staff MFA and finance permissions separate from ordinary admin access | Protects private project information. |
| P07 | Stage status before a whole-project percentage | Avoids unsupported precision. |
| P08 | Continuous upload; deliberate visit submission | Uploading a file should not trigger an unfinished review. |
| P09 | In-app owner conversation with technician and Afemel operations | Keeps coordination in one accountable channel. |
| P10 | Paid always-on backend before customer launch | Avoids development-host sleep behavior in the live service. |

## Open business decisions

| Decision | Proposed owner | Needed by |
|---|---|---|
| Service packages, included visits, extra visit charges, cancellation rules | Founder and operations | Pilot onboarding |
| Review turnaround, escalation coverage, owner response expectations | Operations and technical lead | Pilot onboarding |
| Which work requires a specialist or an in-person technical inspection | Technical lead | Checklist design |
| Staff qualification verification and responsibility boundaries | Founder and technical lead | Staff onboarding |
| Site access consent and rules for unannounced visits | Operations | Scheduling launch |
| Original media and document retention; export and deletion policy | Founder and operations | Production data collection |
| Which contracts or ownership documents must be collected | Founder and operations | Project onboarding |
| Owner co-member invitation authority and finance editing rights | Founder | Membership implementation |
| Exact visual branding, including logo and palette | Founder and design | Interface implementation |

## Open engineering decisions

Prove interrupted background uploads on target Android and iOS devices before choosing the native upload library. Select hosting regions after measuring performance from Ghana and considering the chosen providers' available regions and data handling requirements. Confirm production backup retention, recovery objectives, video limits, and email delivery configuration before launch.

No report deadline, retention duration, or SLA in this specification is an established commercial commitment. The UI must read those values from configured policies, not hardcode an invented promise.
