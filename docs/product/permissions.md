# Roles and permissions

**Default deny.** Access requires an active account, current project assignment, permission for the action, and permission for the particular record. A role alone does not grant access to every project. Enforce these checks in the backend, including file downloads, search, exports, and notifications.

## Project access matrix

| Capability | Owner | Watcher | Technician | Admin |
|---|---|---|---|---|
| See projects | Own memberships | Active assignments | Active assignments | All |
| See published reports and selected media | Yes | Relevant feedback only | Assigned projects | All |
| See raw visit evidence | No before publication | Own assigned visit evidence | Assigned projects | All |
| Capture visit evidence | No | Assigned visits | Assigned projects if needed | With evidence permission |
| Upload owner evidence | Yes, source labeled | No | No | On behalf of owner, labeled |
| Edit technical assessments | No | No | Assigned projects | Only with technical permission |
| Publish technical reports | No | No | With reviewer permission | Only with reviewer permission |
| See spending | Yes | No | Explicit financial access | Yes |
| Create or correct spending | Yes | No | Suggest estimates only by default | Authorized finance admins |
| See owner contacts | Project team list | No | Relevant project contacts | Yes |
| See site contacts | Yes | Operational subset | Yes | Yes |
| Assign staff and schedule visits | Request only | No | Request follow-up | Yes |
| Manage project membership | Request via Afemel | No | No | Yes |

Watcher access to an assigned property does not expose another watcher's raw submissions by default. Technicians can share specific previous evidence or instructions when needed. Financial access is an explicit project permission, not an automatic technician entitlement.

## Document access matrix

| Category | Owner | Watcher | Technician | Admin |
|---|---|---|---|---|
| Technical plans and specifications | Yes | Selected extracts only | Assigned projects | Yes |
| Visit instructions | Published context as needed | Assigned visits | Assigned projects | Yes |
| Contracts and receipts | Yes | No | Explicit grant | Authorized admins |
| Personal or ownership documents | Yes | No | Explicit exceptional grant | Specifically authorized admins |
| Internal review notes | No | No | Assigned projects | Authorized staff |
| Published reports | Yes | Selected feedback | Assigned projects | Yes |

This matrix deliberately limits routine sensitive-document access even though admins have portfolio oversight. An audited, exceptional override can support senior administrators when necessary.

## Contact boundaries

Watchers receive the assigned technician, Afemel support, and approved site access contacts. Owner phone numbers and emails must also be removed from watcher-accessible metadata, drawing title blocks, filenames, and extracts. Review extracts before sharing. Contact hiding reduces exposure but cannot prevent off-platform introductions or all scams.

## Revocation and combined roles

Record assignment start and end dates. Reassignment immediately blocks new server access for the former staff member; do not rely only on long-lived token claims. Preserve their authorship and audit history. Previously downloaded information cannot be remotely recalled with certainty.

For a user with multiple roles, evaluate explicit permissions per project and offer a clear workspace switch. Do not automatically combine every permission across projects. Watcher offline caches are limited to operational material; sensitive owner data should never enter that cache.
