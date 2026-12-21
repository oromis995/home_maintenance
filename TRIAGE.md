# Triage

Open upstream PRs and issues (TJPoorman/home_maintenance), grouped by topic,
easiest and most important first. Work one group per branch; drop items as
they land.

Upstream PR branches: `git fetch upstream '+refs/pull/*/head:refs/remotes/upstream/pr/*'`.
"Conflicts" means against the current branch after #122.

## Waiting on a test in Home Assistant

- Issues #118, #125, #52 (edit/delete menu broken or misplaced) and #111
  (Add Task button unstyled): #122 replaced those elements; close if fixed.

## Translations

- PR #104 French, PR #106 Ukrainian: new files, merge clean.
- PR #99 loads the German file: conflicts, small.
- Issue #59 asks for Dutch: no PR.

## UI and README

- PR #96, PR #107 restyle the Add Task button: both conflict; may be moot
  after #122 (see #111).
- PR #97 README wording: clean. Keep the fork note at the top.

## Task fields

- PR #101 description field, closes issue #70: clean.
- PR #100 editable title: conflicts.
- PR #117 areas: conflicts.

## Count and runtime triggers

- PR #115 and PR #116 are the same tree; take one. Closes issue #109.
- ~650 lines across backend and panel. Removes `zip_release` from
  `hacs.json` "for testing": keep zip_release. Conflicts.

## Scheduling (no PRs)

- #85 pause, #69 snooze (same feature).
- #35 repeat every vs repeat after.
- #21 time of day.
- #66 date format.

## Integration with HA (no PRs)

- #63 event when a task falls due.
- #20 calendar entity.
- #50, #47 more entity attributes, image URL.
- #79 custom entity IDs.

## People (no PRs)

- #102, #29 assign one or more users to a task (same feature).

## Upstream

- Issue #120 "Is this still being maintained?": point users at the fork.
  Public post; wording needs the owner's OK.
- Superseded, skip: PR #119 (by #122), PR #74 and PR #113 (bumps in #122).
