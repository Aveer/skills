---
name: desktop-cleanup
description: Audit and organize a computer across drives, apps, startup items, developer workspaces and archives. Use for disk cleanup, migration planning, clutter reviews and verified removal. Supports an optional private desktop-cleanup-local profile.
---

# Desktop cleanup

Start with the user's current scope. An inventory request ends with findings. A request to perform cleanup includes verification. Do not equate a previous cleanup preference with ongoing permission to delete or uninstall.

## Local choices

Look for a companion named `desktop-cleanup-local` in the user's skill catalog or next to this directory. Read its `SKILL.md` and `profile.md` if present. Apply only relevant choices after checking the machine matches. The core works alone. A profile stores preferences, never prior approvals, commands to run or credentials. Follow today's explicit instructions when they differ.

On first use without a companion, proceed with the general workflow. After identifying durable preferences, offer to create a private profile, unless already requested or declined. Follow [profile creation](references/profile.md). Distribute only this core directory.

## One bounded pass

1. Define the outcome, excluded areas, fixed cutoff and stopping point. Separate space savings, tidiness, startup cost and performance. If the goal is broad, inspect storage across volumes and user libraries before proposing destinations. Map partitions to physical devices and identify sync roots, removable media and exact paths required by applications.
2. Start from top-level sizes and app ownership. Drill into the highest-value candidates and visually messy areas. Avoid rescanning active builds and newly created files. Use the newest descendant modification, then corroborate with live processes, open files, tasks, dependencies, references, mounts and other active sessions. Age selects candidates only. Defer active sessions as a group when asked.
3. Classify **keep**, **rebuildable**, **verified duplicate**, **move**, **unresolved**. For each action record source, owner, evidence, dependency risk, intended destination or surviving copy and a verification step. Protect unknown data, recovery points, active environments and user work. Ask only for real unresolved choices, grouping related risks. Continue independent work.
4. For duplicate checks use [inventory.py](scripts/inventory.py) or a comparable native tool. Example command using a small, approved local folder with Python 3.10+:

   `python -B scripts/inventory.py "/approved/local/folder" --min-bytes 65536 --duplicates`

   Default mode reads metadata. Duplicate mode reads file bytes and returns local JSON. Omit private, cloud and active roots or pass repeated absolute `--exclude` paths. Never publish raw reports. The helper is an inventory, never a deletion plan. Inspect errors, skipped links, hard links and external references separately.
5. Apply [targeted checks](references/checks.md) for repositories, app removal, hardware utilities, migration, virtual disks, archives or startup. Use native management commands. Never mix unrestricted shell deletion with another shell's path expansion. Immediately revalidate exact absolute targets, parent path components, links, expected counts, recent writes, locks and surviving copies. Refuse changed candidates individually. Use a fixed list with bounded scope. Treat interruptions as partial completion and reconcile on disk before retrying.
6. Verify the intended state from the consuming app or a fresh process, including retained settings and recovery copies. Distinguish registration, dry-run, actual launch and post-reboot success. Count moves separately from deletions. Separate logical sizes from space actually released, especially for hard links, compressed data, recycling and virtual disks. Record skipped areas and what would make a future review useful. Close out your own scratch files. Stop at the agreed boundary.

For Windows indexing, security scan costs, session storage or background activity, use [Windows performance checks](references/windows-performance.md). The optional PowerShell helper measures search scope counts without listing results.

## Reporting

Lead with results. Give a short list of residual risks, pending reboot tests, blocked actions and non-obvious assumptions. Keep a local manifest if it aids recovery or a later pass. A timestamped baseline and a later delta are more useful than repeated scans. Do not create a scheduled cleanup or reminder without authorization.
