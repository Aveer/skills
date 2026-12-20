# Creating a private companion

Ask which recommendations should persist when the answer is unclear. Keep only preferences with lasting value. On a first pass, discuss storage roles, fixed paths, protected categories, acceptable rebuild costs, stale-work thresholds, report location and permission preferences. Use existing answers and skip irrelevant questions.

With consent, create a sibling directory called `desktop-cleanup-local` in a private, discoverable user skills directory. Copy [the entry template](../assets/local-entry.md) to its `SKILL.md`. Copy [the profile template](../assets/profile.md) to its `profile.md` and replace the prompts with confirmed details. Omit unknowns. Keep it outside the public core. If present, merge changes rather than overwriting. Validate the two skills separately and check discovery.

A companion may be invoked directly, in which case it reads the general skill once. When the general skill has already loaded it, apply the profile without recursion. If installed on another machine, verify the machine match before applying paths. With no match, start with the general rules. The user can disable personalization by removing the companion from discovery.

Never persist credentials, exported account data, private inventories, chat IDs, lists of approvals or a permanent delete list. Treat a one-off removal, temporary exception and volatile free-space figure as pass-specific evidence. Keep benchmark results, one-time diagnoses, package versions and pending restart checks in the local report. If the owner requests a private repository, verify its visibility before publishing and compare the deployed profile with the committed source. Review the public package separately for local paths and identifiers before sharing.
