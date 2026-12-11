# Documents and versions

Documents include plans, specifications, contracts, receipts, approved instructions, and published reports. Collect only what the monitoring service needs. Avoid making personal identity or ownership evidence a routine requirement without a defined purpose.

## Classification and access

Apply a category and explicit audience to every document. Use the [document access matrix](../product/permissions.md#document-access-matrix). Owners see their accessible project material; technicians see technical material for assignments; watchers receive only approved visit extracts. Sensitive records require narrower grants even for administrative staff.

A watcher-accessible drawing extract should omit owner details, financial terms, private title blocks, and unrelated pages. Treat redaction as a separate reviewed derivative. Merely covering text visually is insufficient if the underlying file still exposes it.

## Version rules

A document is a logical record with immutable file versions. Each version has a revision label, uploader, received time, status, optional effective date, and change description. Proposed statuses are **Received**, **Under review**, **Current baseline**, and **Superseded**.

Uploading a newer file does not automatically make it the approved baseline. The technician confirms its status and records the source of approval. Reports reference exact version IDs so later updates cannot rewrite the basis of an earlier assessment.

Show the current revision prominently and make older versions available to authorized users. Prevent concurrent baseline changes with a version check. Link approved plan changes to the [change record](../workflows/issues.md#changes-to-the-building-plan).

## File handling

Support common plans and office documents initially, with PDF as the preferred review format. Restrict allowed types, inspect uploaded files, and quarantine material until required validation or malware scanning succeeds. Do not execute or inline-render arbitrary active document content.

Downloads require a fresh permission check and a temporary URL. File names, preview images, extracted text, and search indexes must inherit the same restrictions as originals. A file URL is a temporary access credential and should not be logged or sent in routine email.

## Retention and export

Define retention by category before production. The app needs controlled archive, export, and deletion processes, with audit records. Soft deletion alone is not a retention policy, and deleting a database row does not remove the associated file and derivatives.

Export only records accessible to the requester. Recheck permission before download and expire export artifacts. Disclose any policy exceptions that affect deletion through the applicable service policy; this specification does not set legal retention periods.
