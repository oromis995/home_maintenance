# Working on this fork

Fork of [TJPoorman/home_maintenance](https://github.com/TJPoorman/home_maintenance).
Work lands here; upstream may merge any of it, so keep it mergeable.

## Remotes

- `origin`: oromis995/home_maintenance. `upstream`: TJPoorman/home_maintenance.
- Upstream PRs: `git fetch upstream '+refs/pull/*/head:refs/remotes/upstream/pr/*'`.

## Workflow

- Follow `CONTRIBUTING.md`: branch from `main`, update docs, run
  `scripts/lint`, test, open a PR into the fork's `main`.
- Lint is ruff at the version in `requirements.txt`; CONTRIBUTING's black
  mention is outdated.
- CI runs on standard GitHub-hosted runners, free for public repos. No
  larger runners.
- `TRIAGE.md` groups open upstream PRs and issues by topic, easiest and most
  important first. One group per branch. Drop items as they land; PRs and
  commits record what was done.

## Upstream mergeability

- Fork-only changes go in their own commits: fork links in the manifest and
  README, the README fork note, `TRIAGE.md`, this file.
- Merge upstream PRs with `git merge --no-ff upstream/pr/<n>` so the
  authors' commits stay intact.
- The README fork note is the owner's wording; don't edit it.

## Commits and PRs

- Commit: `type(scope): header`, 0 to 5 bullets, lines at most 72 chars,
  footer `Co-Authored-By: Claude`.
- Author email: `54419741+oromis995@users.noreply.github.com`.
- PR body: the problem first, then one `**change:** reason` bullet per change.
  No emojis. Ends with `Co-Authored-By: Claude`. The owner reviews it before
  it's submitted.
- Upstream issues and comments are public; the owner approves the wording.

## Panel build

- In `custom_components/home_maintenance/panel/`: `npm install --ignore-scripts`,
  then `npm run build`. Commit the rebuilt `dist/main.js` with its source.
- `package-lock.json` stays gitignored, as upstream has it.
- Verify a prebuilt `main.js` from a PR: install with
  `npm install --ignore-scripts --before=<PR commit date>`, rebuild, compare
  SHA-256.

## Versions and releases

- The only version is the release tag. The release workflow writes it into
  `manifest.json`; the panel label, device version and panel cache-busting
  read it from there. Never hand-edit a version.
- Release: merge the PR, then publish `vX.Y.Z` on `main`. The workflow builds
  `home_maintenance.zip`, which HACS installs (`zip_release` stays on).
- The zip must hold every runtime folder (`translations/`, `panel/dist/`,
  `brand/`); add new ones to `release.yml`.

## Testing

- Unit tests in `tests/` cover main functionality only; keep them short and
  few. CI (`tests.yml`) runs them on HA at `hacs.json`'s minimum and at the
  version pinned in `requirements.txt`.
- The harness is `pytest-homeassistant-custom-component`; each release pins
  one HA version. Raising either HA version means switching to the harness
  release that pins it: in `requirements.txt` or in `tests.yml`.
- Install with HA's `package_constraints.txt` for that version (as
  `scripts/setup` does), or dependencies drift from what HA pins.
- The panel is what HA updates break: HA's frontend removed `ha-md-menu`
  in 2026.3. `test_panel.py` checks every `ha-*` element the panel uses is
  defined in that HA's `home-assistant-frontend` (version from HA's
  constraints). It catches removed or renamed elements, not changed behaviour.
- `test_init.py` stubs the panel's registration and looks sensors up by task
  ID, since HA's entity ID naming varies by version.
- `config_flow.py`'s `VERSION = "1.1.0"` is a string where HA expects an int.
  Existing entries store that string, so leave it.
- The owner tests on their own Home Assistant through HACS, after release.
- Tasks live in `/config/.storage/home_maintenance.storage`; updating the
  integration's files leaves them in place.

## Local

- Scratch files go in `.scratchpad/` (excluded via `.git/info/exclude`),
  including the ruff venv.
