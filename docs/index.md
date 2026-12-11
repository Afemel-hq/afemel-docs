# Afemel product and engineering documentation

**Independent construction monitoring for people building back home.**

Afemel helps people in the diaspora understand what is happening on their construction projects in Ghana without having to travel to supervise every stage. Watchers collect site evidence. Assigned technicians review it against the relevant plans and communicate clear findings to the owner.

The product should reduce chasing, uncertainty, and coordination work. A clean interface supports that promise; dependable visits, reviewed updates, and visible follow-through deliver it.

## Read the specification

| If you are working on | Start with |
|---|---|
| Product scope and responsibilities | [Purpose and scope](product/overview.md) |
| User access and privacy | [Roles and permissions](product/permissions.md) |
| Screens and interaction design | [Design principles](experience/design.md), [owner screens](experience/owner.md), [staff screens](experience/staff.md) |
| The core service | [Visits](workflows/visits.md), [review](workflows/reports.md), [issues](workflows/issues.md) |
| Reliable field capture | [Offline capture and sync](workflows/offline.md) |
| Implementation | [Architecture](engineering/architecture.md), [data model](engineering/data-model.md), [API outline](engineering/api.md) |
| Launch planning | [Stack and costs](delivery/stack-costs.md), [roadmap](delivery/roadmap.md), [acceptance criteria](delivery/acceptance.md) |

## Current baseline

| Area | Direction |
|---|---|
| Launch market | Ghana, serving owners living abroad |
| Platforms | Android and iOS apps plus a responsive web application |
| Roles | Owner, watcher, technician, admin |
| Visits | Recurring monitoring and additional visits, with controlled schedule visibility |
| Owner evidence | Published only after technician review |
| Finances | Record budgets and spending; no money movement |
| Mobile resilience | Save locally first, automatically upload when possible, retain pending work |
| Application stack | Java and Spring Boot; React and TypeScript; React Native and Expo; PostgreSQL |
| Low-cost infrastructure | Neon, Cloudflare R2 and Pages, managed authentication; Render Free for development only |

## How to interpret this document

Version **1.0**, dated **28 November 2026**. This is a build specification, not a claim of implemented functionality. **Agreed** requirements come from the founder discussion. **Proposed defaults** make the design concrete and can be changed before implementation. **Open decisions** require a business or technical choice; they are collected in the [decision register](product/decisions.md).

Provider prices and limits are a dated snapshot. The [sources](delivery/sources.md) identify official documentation. No real customer information belongs in this documentation site.
