# Offline capture and sync

The mobile application saves work locally first and treats automatic upload as the normal path. Local saving is a persistent buffer and backup, not an extra task the watcher must remember.

## Durable local capture

Copy media into persistent app-private storage, not a temporary camera cache. Record notes, checklist answers, local IDs, checksums, and queued operations in SQLite. If saving fails or storage is nearly full, explain that immediately and do not display a successful save.

Files and SQLite records cannot share a single database transaction. Use a recoverable sequence: finish writing the file, persist its queue record, then mark capture complete. On startup reconcile unfinished captures and orphaned files. Do not silently discard evidence after a crash.

Cache only assigned operational data and selected reference extracts. Refresh assignments whenever connected. If the assignment has been revoked, the server rejects new changes; preserve pending local evidence for a supervised recovery decision without restoring the former user's access.

## Upload queue

| State | Meaning | User action |
|---|---|---|
| Saved on device | File safely stored, waiting to upload | Usually none |
| Uploading | Transfer running | View progress if desired |
| Paused | Network unavailable or data policy blocks transfer | Automatic retry when eligible |
| Needs attention | Repeated error, expired access, invalid file, or insufficient space | Specific recovery instruction |
| Uploaded | Server confirmed storage and integrity checks | None |

Persist multipart upload IDs, completed parts, retry counters, and finalization state. Retry with backoff and refresh expired upload URLs. Use stable client-generated IDs and idempotent API requests so retries cannot create duplicate files or visits.

Connectivity is a hint; a connection can still lack usable internet. Start transfers when possible, handle actual request failures, and resume on app open. Proposed default: notes and photos may use cellular; large-video cellular use is configurable. Tell the watcher when a Wi-Fi policy is delaying a submission.

## Background limitations

Android and iOS control background execution. The app must attempt eligible background transfer, resume automatically when reopened, and accurately display remaining work. Do not promise immediate upload after connectivity returns or indefinite work after a user force-quits the app. Expo documents these restrictions in its [BackgroundTask reference](https://docs.expo.dev/versions/latest/sdk/background-task/).

Validate a native transfer implementation in Expo development builds on real target phones. A recurring JavaScript task alone is not the entire upload solution. Reboot, app termination, low-power conditions, spotty cellular, expired credentials, and large videos are acceptance scenarios.

## Submission and conflict handling

Media uploads continuously while the visit remains editable. **Submit visit** records intent and locks that submission snapshot. The visit becomes **Ready for review** only after required files have been finalized and accepted. Changes after submission are explicit supplements or reviewer-requested edits.

Use record versions to reject conflicting checklist edits instead of silently overwriting newer work. Reports and financial corrections require online server confirmation. A local acknowledgment means saved locally; a server acknowledgment means synchronized. Show the difference.

## Local retention

Delete local originals only after verified server storage and the configured retention interval. Keep unsynchronized evidence unless the user explicitly abandons it through a clear recovery flow. A phone backup cannot protect against device loss before upload; operations should see aging pending-upload indicators when the device has reported them.

Logout should warn about pending work, block access to the cached workspace, and preserve protected pending files where feasible. Do not upload one account's pending data using another account's session.
