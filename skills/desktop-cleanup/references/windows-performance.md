# Investigating background work on Windows

Use this when file churn, intermittent stalls or a large search catalog complicate cleanup. Pick the narrowest observation that can distinguish the competing explanations. Keep machine-specific evidence local.

## Search indexing

1. Measure the catalog, pending work and the folders contributing results separately. An item in the notification queue may refer to an existing or deleted record. Never add queue depth to catalog size.
2. Run `scripts/measure-search.ps1 -LiteralPath @($firstFolder, $secondFolder)` from the skill directory in PowerShell with existing absolute local paths. Scope numbers are one-based in argument order. The helper uses the Windows Search provider, returns counts without enumerating result rows, and rejects links and network volumes. Use only disjoint scopes for totals. A null count means the query did not yield a usable total. A zero count cannot prove an exclusion.
3. Compare two snapshots of each large subtree with the whole catalog. Growth under an old date can be an indexer catching up. Check current file writes independently. Preserve search for finished documents and prefer narrow exclusions for reproducible high-churn working files.
4. With authorization, change scope through Windows Search and preserve child rules. Record the previous effective state and how to undo the change. Verify the changed folders and an unaffected sibling from a fresh process. Old results may disappear gradually. Allow the queue to settle before comparing matched workloads. A drop in indexed items does not predict a frame-rate gain.

## Identify the caller

- Separate logical process I/O from physical storage counters. Attribute traffic by volume, then map volumes to devices. Record duration, sample interval, missing samples and the observer's own load. Compare typical and worst windows. A one-second average can hide a short stall.
- For WMI load, group short diagnostic events by client PID, lifetime, operation and class. Check the owning service and signature. Count repeated stages separately from unique requests. Measure provider and client CPU independently. Do not retain complete queries or command lines.
- For Defender load, use its performance analyzer in a bounded window. Compare scan count, total duration, median and worst scan. Process and extension rankings can describe the same scans. Neither sum measures CPU time or application blocking. Restrict raw trace access and dispose of the temporary trace after validating the report.
- Distinguish search scope from antivirus policy. Check the volume's actual Dev Drive trust and Defender performance mode. ReFS alone does not establish either. Performance mode still scans files. Prefer supported storage settings and reducing unnecessary writes. Never treat a busy process as grounds to exempt a whole user profile, executable, extension or drive from protection.
- For transient network allocation failures, compare TCP and UDP across boots. Count distinct dynamic ports by family, including bound sockets. Sample at incident time. If occupancy is low, inspect reservation failures and status codes before recommending changes to port ranges. Verify the monitor received relevant events, report gaps, and distinguish a process requesting a port from a process retaining many ports.

## Session data and hardware

- Separate worktree roots, temporary work folders, conversation data, databases and application-managed output. A worktree setting can affect only one of these. Check new writes in a fresh session. Treat an empty generated directory as a weak signal. Compare timestamps of source files with Git metadata touched by path repairs. Reconcile loose scripts and test evidence independently of clean checkouts.
- Compare saved tuning profiles with effective driver readings after the startup app exits. Where supported, compare the complete set of matching points and units. Treat a short functional test, sustained stability, resume and real game behavior as separate results. Map each active display to its own mode before interpreting refresh rates.

## References

[Windows Search query counts](https://learn.microsoft.com/en-us/windows/win32/search/-search-sql-rowset-properties) · [Scope changes](https://learn.microsoft.com/en-us/windows/win32/api/searchapi/nf-searchapi-isearchcrawlscopemanager-adduserscoperule) · [WMI diagnosis](https://learn.microsoft.com/en-us/troubleshoot/windows-server/system-management-components/troubleshoot-wmi-high-cpu-issues) · [Defender performance analyzer](https://learn.microsoft.com/en-us/defender-endpoint/tune-performance-defender-antivirus) · [Dev Drive protection](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-endpoint-antivirus-performance-mode)
