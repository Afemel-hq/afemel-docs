# Security and recovery

Afemel holds private plans, location information, contact details, financial records, and evidence about valuable property. Security must be built into record access and file delivery.

## Access controls

Use managed authentication and require MFA for staff as a proposed default. Keep application permissions in the backend, scoped to current assignments and explicit capabilities. Apply the same policy to API records, search, previews, exports, and notifications.

Mobile credentials belong in platform secure storage. Protect web sessions using an appropriate secure-cookie or token architecture, with CSRF protection when cookies authorize requests and strict CORS rules. Do not keep permanent cloud storage credentials in either frontend.

Invitation and recovery links expire and are single-use where applicable. Log sensitive administrative actions, membership changes, financial corrections, report publication, and document access authorization. Avoid recording private content in ordinary analytics or logs.

## Files and local data

Use TLS in transit, provider encryption at rest, private buckets, short-lived URLs, and scoped server credentials. Uploads enter validation or quarantine before use. Restrict size and types, scan documents where supported, and keep active content out of inline previews.

SQLite is not automatically an encrypted vault. Restrict the offline cache to operational material and use platform protections, with application-level database or file encryption where the threat model requires it. Test logout, device sharing, account switching, and revoked assignments. A device already holding a downloaded file cannot be guaranteed remotely erased.

Signed URLs remain usable for their validity period. Keep expiry short and do not promise instantaneous revocation of already issued URLs. Stop issuing new ones immediately when access changes.

## Audit and incident response

Keep append-oriented audit history with restricted modification rights. Preserve original report and document revisions. Record who performed exceptional access and why. Provide a way to suspend an account, end assignments, revoke sessions where supported, and investigate a reported scam or incorrect publication.

Define an incident owner and contact route before launch. Logs, backups, and exports need their own retention policy. Avoid duplicating production records in development.

## Backup and recovery

A managed database is not a backup strategy by itself. Before customer launch, configure database backups and recovery retention, object versioning or an equivalent recovery mechanism where appropriate, and a tested restore process. Verify exact features on the chosen plans.

Proposed initial engineering objectives are recovery of the database to within 24 hours of data loss and restoration within one working day. These are planning targets to approve and test, not promised customer SLAs. Improve them as the service requires.

Restore testing must verify relationships between database records and stored files. Preserve object keys and report references, and avoid cleanup jobs deleting objects needed by retained backups. Local pending media is vulnerable to phone loss until upload succeeds.

## Production readiness boundary

Do not launch the customer service on Render's sleeping free instances. Confirm current hosting behavior, backups, alerts, quotas, secret management, staff access, and an operational recovery owner before production. Region and data-handling choices require review before real customer documents are collected; this document does not establish legal compliance.
