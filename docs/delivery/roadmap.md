# Implementation plan

Build around a complete visit-to-report experience before expanding secondary features. Phases describe dependency order rather than promised dates; team size and the upload prototype determine estimates.

## Phase 1 Prove field reliability

Implement a mobile capture prototype using persistent files, SQLite, a durable queue, and private object storage. Test Android and iOS background transfers, network loss, app termination, restart, duplicate retries, and large videos. Confirm acceptable image quality and data use on representative watcher phones.

**Exit condition:** captured evidence survives interruptions and eventually synchronizes without duplicate records or false success. Document operating-system limits and any required native module. This phase can change the mobile implementation details without changing the product requirements.

## Phase 2 Establish access and projects

Implement authentication, invitations, project memberships, assignments, contacts, lifecycle, and role-specific navigation. Add the database migrations, private file authorization, audit logging, and synthetic staging projects.

**Exit condition:** owners and staff can access only permitted projects and record categories, including API calls made outside the UI. Reassignment revokes new access.

## Phase 3 Complete the monitoring loop

Add visit scheduling, checklist templates, evidence submission, review queues, draft reports, publication, owner overview, reviewed gallery, issues, and decision requests. Support failed access attempts, additional evidence, and amendments.

**Exit condition:** a real test visit can move from schedule to capture to review to publication, and an issue can be resolved using a second visit. No raw evidence leaks into owner views.

## Phase 4 Add supporting records

Implement document classification and revisions, approved plan changes, financial record types and adjustments, project communication, notification delivery, and admin exception queues.

**Exit condition:** reports retain exact drawing references; financial totals avoid double counting; contacts and messages respect audience boundaries.

## Phase 5 Prepare a controlled pilot

Choose paid production backend hosting, configure backup retention and alerts, run restore drills, confirm staff training and site access procedures, and complete accessibility and device testing. Agree review coverage, retention, service packages, and reporting commitments.

**Exit condition:** the [acceptance criteria](acceptance.md) pass, named staff own operational exceptions, and a small invited pilot can be supported. Resolve blocking policy decisions before collecting production material.

## Phase 6 Refine from measured use

Use pilot evidence to improve checklists, reminders, report wording, navigation, and media settings. Consider weighted completion, billing, external contact accounts, SMS or WhatsApp, advanced streaming, or integrations only after the core workflow performs reliably.

## Deferred complexity

Start with one backend and PostgreSQL-backed jobs. Avoid adding microservices, Kubernetes, a separate search cluster, multiple databases by role, or AI-based approval without a demonstrated need. Revisit these choices only when measured requirements justify them.
