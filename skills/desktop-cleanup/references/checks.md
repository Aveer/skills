# Checks by target

## Files and archives

- Group equal logical sizes, then compare SHA-256. Treat paths sharing a file ID on one volume as aliases. Deduplication across complete packages, independent backups, linked assets or intentionally different project names changes semantics even with identical bytes. Label the surviving owner before removal. Avoid substituting writable hard links for copies.
- Verify zip membership by relative path, byte size and hash, including hidden files. Detect duplicate names, case collisions, paths escaping the root, symbolic links, special streams, permissions and empty directories that matter. Test a restore into isolated scratch when the archive will become the only copy. Do not execute restored content. A Git archive may omit untracked files, submodules and large file storage objects.
- A junction, mount, directory symlink or cloud placeholder can cross boundaries. Never follow it during deletion. Inspect the target, incoming links, app references and parent components separately. Do not treat unreadable folders as empty.
- On a volume change, copy into an empty destination, verify the manifest, switch the supported setting, restart only the authorized consumer and verify a new write. Keep the source until success. On the same volume a checked rename may suffice. Keep rollback data separate from long-term archives. A second partition on the same disk cannot cover device failure.

## Hardware utilities and updates

- Map each optional module to the device and feature it serves. Check the installed files, device bindings, active services and saved profiles. A bundle and its child installer can describe the same installation. Compare the package ID, publisher, install location and actual consumer before accepting a suggested update.
- Separate lighting, monitoring, tuning and cooling. Check which controller owns each fan or pump. A saved curve alone cannot establish the wiring. If removing a controller could change cooling, protect its settings and a verified recovery installer until a cold start confirms the expected behavior.
- Keep the driver store and installer repair cache under their native managers. Check disconnected devices and rollback needs before retiring older packages. A shared filename or a newer version alone is insufficient. Verify any disposable downloads separately, including locks and pending updates.
- Schedule changes around active builds, games and pending reboots. Check the registration, running version and dependent features separately. Record remaining loaded files for a later check after the consumer exits.

## Performance complaints during cleanup

- Reproduce the same workload before and after each isolated change. Distinguish idle from active use, compare time and responsiveness alongside event counts, and confirm the actual visibility and workload. Keep traces in local evidence.
- For suspected connection leaks, separate requests, failed attempts and concurrent local ports. Track peak usage, states, process ownership and event times. A closed connection can lose its owner. Use a time-limited sampler with a stop condition and avoid recording payloads, addresses or command lines.

## Repositories and workspaces

- Identify primary repositories, linked worktrees, clones and source exports separately. Check registered worktrees in both directions, attachment metadata, recent use and locks. Check staged, unstaged, untracked, ignored and sparse paths, stash, branches, tags, reflogs, unreferenced objects, nested repositories, submodules, LFS, alternate object stores and dependent clones. Check generated dependencies for private patches and local-only packages.
- Compare exact object IDs and ancestry with current remote refs. A remote-tracking ref can be stale. A pull request, a locally reachable object, a remote commit and inclusion in the main branch are distinct evidence. When IDs changed, verify matching changes including before/after blobs. File matches across different commits may never have existed together. Report these as distinct, without claiming an exact backup.
- Preserve unique work, recovery copies and active or attached worktrees. For a released clean linked checkout use the owning repository's worktree removal without force and confirm surviving refs. Avoid broad pruning. Do not message other sessions without the user's permission.

## Software and startup

- Cross-check registrations, package owner, actual executable, user and system scope, current services, tasks, shell associations, shortcuts, profiles and updater state. Use the registered uninstaller after verifying its identity. Check for pending restart and leftover profiles separately. Do not expose browser data, keys or account details. Sync can propagate changes to other devices.
- Missing files or an absent device are leads. Verify ownership before removing integrations, drivers or runtime libraries. A bundle and its installer component can appear twice. Prefer supported maintenance over editing system-managed paths. Leave downloads in active transactions alone.
- Verify both trigger configuration and actual timing. Separate UI, background service, watchdog and drivers. Never infer that a service can stop because its window closed. For an authorized delayed exit use a narrow executable allowlist, current user session, bounded detection, per-process minimum runtime, PID plus creation-time recheck, graceful exit first, a preview and an observable result. Preserve later manual launches. Elevated jobs require trusted code and a controlled update path. Measure game or workload effects before claiming any improvement.
- For virtual disks, identify the owning manager and independent engines. Account separately for guest data, host allocation and reclaimable space. Use the manager's relocation tools and verify a clean shutdown before offline maintenance. Restore original service states. Treat applications' data stores as consistent units, including sidecars and journals.
