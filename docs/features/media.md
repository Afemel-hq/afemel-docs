# Media and provenance

## File organization

Store original files and generated previews in private object storage. PostgreSQL holds project and visit links, uploader, source, capture and upload times, object keys, file characteristics, hashes, processing state, review selection, and access classification.

The Media tab is a filtered view across published report selections. The visit view references the same file records. Do not create uncontrolled duplicate copies for each screen.

## Provenance

| Field | Purpose |
|---|---|
| Source | Distinguish in-app watcher capture, imported watcher media, technician evidence, and owner-provided material. |
| Captured at | Device-reported capture time, with timezone or offset when known. |
| Received at | Server-generated receipt time; independent of the device clock. |
| Location and accuracy | Optional capture location and reported accuracy; mark missing readings. |
| Author and visit | Identify account, assignment, visit, and submission snapshot. |
| Integrity hash | Detect byte changes and help identify duplicates; does not prove the scene is authentic. |
| Derivative lineage | Connect thumbnails or compressed playback copies to the original. |

Timestamps, metadata, and GPS can be absent or manipulated. They support review rather than prove authenticity. Keep source distinctions visible to technicians. Avoid claiming a photograph is verified simply because it has coordinates.

## Review and visibility

Upload state, processing state, and publication are independent. Uploaded evidence is private to authorized staff until explicitly selected into a published report. Hiding it in the owner interface is insufficient: gallery queries, thumbnails, downloads, exports, and notification payloads must all enforce the rule.

The owner may access their own supplied material before Afemel reviews it, but it remains labeled as owner-provided. Staff assessments remain unpublished until approved. Strip unnecessary location metadata from owner playback copies when it does not serve the review.

## Delivery and quality

Generate thumbnails and economical playback copies while retaining originals under policy. Do not alter the original to make it look better. Preserve measurements and detail needed for assessment. Avoid uploading every video as 4K by default; choose capture presets after testing evidence quality, data usage, and device capability.

Configure file size and duration limits, supported formats, and cellular upload thresholds after the upload prototype. Validate actual content types and size server-side. Use authorized short-lived URLs for upload and viewing; never make the project bucket public.

Long videos may eventually justify adaptive streaming. R2 object storage alone does not transcode or provide a complete streaming product. Budget processing separately. Clean up abandoned multipart uploads and orphaned objects through a safe scheduled job.
