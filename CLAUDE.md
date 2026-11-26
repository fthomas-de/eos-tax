# Working on eos-tax

Alliance PvE tax tracking for Alliance Auth 5.2, reading the corporation
wallet journals that corptools collects. `README.md` says what the app does;
this file says how to work on it; `docs/HANDOVER.md` says where the work
currently stands; `docs/DECISIONS.md` holds the user's lasting decisions -
read it only when a task touches them (`grep` or one section).

## Where things are

| | |
|---|---|
| This app | `~/aa-dev/working/eos-tax/eos_tax` |
| Alliance Auth instance | `~/aa-dev/working/myauth` (has `manage.py`) |
| Alliance Auth source | `~/aa-dev/working/allianceauth` |
| Virtualenv | `~/aa-dev/venv` |
| Collected static | `/var/www/myauth/static` |
| Dev server | `http://127.0.0.1:8000` |

Everything runs from the Alliance Auth instance, not from the app directory:

```bash
cd ~/aa-dev/working/myauth
```

## Commands

```bash
~/aa-dev/venv/bin/python manage.py test eos_tax --keepdb --noinput
```

`myauth`'s own console log handler is set to `DEBUG` (useful for watching the
dev server live), which turns that command into mostly
`allianceauth.hooks`/`signals`/`authentication` noise - the bulk of what a
session reads back for a run that only needs `OK` or one traceback.
`~/bin/eos-test` wraps it and drops exactly the DEBUG/INFO lines the console
handler adds, nothing else - a real traceback, `WARNING` or `ERROR` still
comes through:

```bash
eos-test                          # eos_tax, whole suite, quiet
eos-test eos_tax.tests.test_bots  # one module
eos-test eos_tax --fresh          # rebuild the test database first
```

It lives in `~/bin`, not in this repo - personal tooling for whichever
environment is running it, not part of the app.

- `eos-test` always exits 0 (it ends in a `grep`): look for `FAILED (` and
  the test name, never the exit code. Grep for `^Ran|^OK|^FAILED`, not
  `tail` - stderr and stdout interleave and the result line falls out.
- It takes one test label per call, and it runs under `bash -l`.
- `test_aa_dev` is shared with other sessions: run with
  `EOS_TEST_DB=<own name>` while another may test.
- Editing `~/bin/eos-test` through `\\wsl.localhost` drops its execute bit
  - `chmod +x` afterwards.

`eos-test` keeps the test database between runs (`--keepdb`). Building it
runs every migration of the instance on MySQL - 70 to 100 seconds, against
about 20 for this whole suite - and every app of the instance shares that
schema. Django still applies a new migration to the kept database; a
migration rewritten after it was applied, or another branch's schema, needs
`--fresh`. The suite at `/commit` always runs fresh.

The suite runs serially. `--parallel 4` saved only seven of 26 seconds,
does not migrate its kept clone databases (after a new migration it fails
with an unpicklable traceback that says nothing), and hangs on a failing
subtest.

```bash
~/aa-dev/venv/bin/python manage.py makemigrations eos_tax
```

```bash
~/aa-dev/venv/bin/python manage.py makemigrations --check --dry-run
```

```bash
~/aa-dev/venv/bin/python manage.py collectstatic --noinput
```

## Release

Read by the personal skills `/commit` and `/push`; the same shape in every
app. Commands run from `~/aa-dev/working/myauth`. Translation tests carry
`@tag("translations")`: between commits the catalogues describe the last
commit, so the suite leaves them out.

- App: `eos_tax`
- Version file: `eos_tax/__init__.py`
- Changelog section: `[Unreleased]`
- Tests while working: `eos-test eos_tax.tests.<module>`
- Suite without translation tests: `eos-test eos_tax --fresh --exclude-tag translations`
- Checks: `~/aa-dev/venv/bin/python manage.py makemigrations eos_tax --check --dry-run`
- Translations: as in `## Translations` - makemessages, fill every `.po`,
  `msgfmt --check`, compilemessages, `.mo` newer than `.po`
- Translation tests: `eos-test eos_tax --tag translations`

## The database is irreplaceable

`aa_dev` holds ESI-pulled corptools data that cannot be fetched again. There
is no binary log and there are no dumps.

- **Never** delete with a range filter on `EveCorporationInfo`. The cascade
  takes the wallet journal with it.
- Address rows by explicit id lists, and write the previous values out first.
- corptools and other foreign apps: read their models, never change their
  schema or their rows beyond what a seed of our own created.

## Code

Comments say **why**, not what. A comment that restates the line is noise; a
comment that names the fault the line prevents is the reason somebody will not
reintroduce it. That is the house style throughout this app - match it.

English everywhere in the code, including comments and docstrings.

Templates use the Alliance Auth standard style unchanged: its Bootstrap 5
classes, its bundles (`bundles/chart-js.html`, `datatables-2-js-bs5.html`),
`{% load sri %}` with `{% sri_static %}` for our own scripts. No custom theme,
no overriding of AA's own look. Prefer an AA or corptools pattern over
inventing one.

CSS lives in `eos_tax/static/eos_tax/css/eos_tax.css`, loaded by `base.html`;
a page adds its own bundle CSS in `{% block eos_tax_css %}`, never by
overriding `extra_css`, which would drop the stylesheet. No `<style>` blocks.

JavaScript lives in `eos_tax/static/eos_tax/js/`, never inline in a template -
`sri_static` cannot hash inline code, and `collectstatic` has to see the file.
Run `collectstatic` after every change to it.

## Tests

Every change gets a test, and every new test gets checked against the broken
version: put the fault back, run the test, confirm it fails, restore the file
and compare its checksum. A test that passes against the broken code tests
nothing. Several tests in this suite only exist because that step caught them
passing for the wrong reason.

Fixtures live in `eos_tax/tests/factories.py`, not in another test module;
page helpers (`read_static`, `read_stylesheet`, `json_script`,
`table_body`) in `eos_tax/tests/base.py`. Assert a Corporation name against
`table_body(response)`, never the whole page: Alliance Auth's sidebar prints
the logged in user's own Corporation before the content.
`settings_numbers()` builds the numeric part of a settings POST from the model
itself, so a new threshold does not silently invalidate every settings test.

Test users get no password, and tests log in with `force_login`. Django
hashes a password with PBKDF2 at about 0.2 seconds a user, which once made
up most of this suite's run time.

Private helpers with arithmetic in them (`_longest_run`, `_typical_hour`,
`_purged_for`) are tested directly with hand-built values. A few numbers decide
their behaviour, and a database round trip only obscures which.

## Payments

A row once marked paid is never unmarked - not by a recalculation, not by
the task, not by any other write. `set_corp_tax` only ever adds the flag;
keep it that way, `TestPaidIsNeverTakenBack` guards it.

## Translations

Seven catalogues: `de`, `es`, `fr_FR`, `it_IT`, `ko_KR`, `ru`, `zh_Hans`. They are only
touched **at a commit** - see below. Everything else stays English.

- EVE jargon stays English in every language: Corporation, Alliance, Character,
  Main, bounty, wallet, Reason, ratter, ESS. `test_translations` enforces it.
  In the English source they are lower case in running text ("the rest of
  their corporation") and capitalised in headings, tab names and column
  titles.
- A `#, fuzzy` entry is **not compiled by msgfmt**. gettext guesses a fuzzy
  translation from the nearest old entry and guesses wrong nearly every time,
  so an unreviewed fuzzy entry ships as English without a warning. Read every
  one; do not trust the suggestion.
- After `compilemessages`, check that the `.mo` files are actually newer
  than their `.po`. It is easy to chain the command behind something that
  exits non-zero - `grep -c` returns 1 when it counts none - and then it never
  runs, silently. `test_compiled_catalogue_should_match_its_source` catches
  it; let it.
- Filling in an empty `msgstr` with a script rather than the Edit tool has
  corrupted a `.po` file before - the `msgid` line vanished, leaving a bare
  quoted string that `msgfmt` refuses to compile. `msgfmt --check -o /dev/null
  <file>` right after any bulk edit catches it while it is still one file to
  revert instead of seven; the Edit tool alone has not needed it yet.
- Plural forms: de/es/fr/it 2, ko/zh 1, ru 3.
- Chinese: Alliance Auth translates the bare column titles "Alliance",
  "Character" and "Corporation" itself and comes first in `INSTALLED_APPS`,
  so on a zh-hans page they read 所在联盟, 角色, 公司 whatever our catalogue
  says - as German shows "Allianz". A distinctive word for a test has to be
  one no other installed app translates: eos-invoices also has 概览.
- Korean: never write a bare `%` that the msgid does not have - msgfmt rejects
  it as a broken format string.
- xgettext reads the source, it does not run it, and it does not descend into
  an f-string interpolation. Bind a translated unit to a local before building
  the string, or it never reaches a catalogue.
- `makemessages` and `compilemessages` run from `eos_tax/`, through the
  instance's `manage.py` by path, with the locales named (`-a` does
  nothing): `~/aa-dev/venv/bin/python ~/aa-dev/working/myauth/manage.py
  makemessages -l de -l es -l fr_FR -l it_IT -l ko_KR -l ru -l zh_Hans`.
  A removed string turns into `#~` in all seven.
- A `%` in a translatable text breaks every catalogue ("0% ingame" reads as
  `% i`): write "without ingame tax" or "zero percent".
- A `msgctxt` entry needs the context in the catalogue test: `read_po` keys
  it `context\x04msgid`.
- `makemessages` without extra flags. `--no-location` strips every `#:`
  line-number comment from all seven catalogues at once - a diff of ~2000 lines
  for a one-string change, and it did not shrink again on the next plain run
  because the flag is not sticky. If that happens, `git checkout` the `.po`
  files and rerun without it.

## Traps

Shell and tools:

- From Git Bash, `/home/...` paths handed to `wsl.exe` get mangled
  (`C:/Program Files/Git/home/...`): use PowerShell or
  `MSYS_NO_PATHCONV=1`. A Git Bash command that reads stdin hangs until the
  timeout - feed `< /dev/null` to test runs started from scripts.
- The Bash tool's `python3` is the Windows Store stub; anything that needs
  Django runs in WSL.
- `pkill -f`/`pgrep -f` inside `wsl.exe ... bash -lc '...'` match their own
  command line and kill that shell: kill by PID or from a script file.
- The Edit tool refuses a file seen only through `grep`/`sed` in Bash: Read
  a few lines of it first, or every edit of the batch fails.
- `gm-transactions.html` and `tests/test_gm_transactions.py` are stored
  with CRLF line endings (`base.html` and `views.py` with LF). The Edit tool
  through `\\wsl.localhost` and a patch script's `read_text`/`write_text`
  write them back as LF: check `git diff --stat`; `sed -i 's/$/\r/' <file>`
  restores.
- `/commit` and `/push` are typed by the user; Claude cannot start them.
- Someone else may migrate and start Celery meanwhile: check
  `showmigrations` before migrating, and leave another's worker alone.

Alliance Auth, corptools, ESI, Celery:

- Alliance Auth wraps every app url in `main_character_required`
  (`allianceauth/urls.py`); only the menu hook runs without a main, hence
  the guard in `payments.main_corporation_ids`.
- corptools' `CorporationHistory` always has an `EveCharacter` (it hangs off
  `CharacterAudit`): a fallback for "history without a character" is dead
  code.
- Saving an esi `Token` moves the character's ownership to the token's user
  (Alliance Auth's signal): use an unsaved stand-in where ownership is what
  a test is about.
- `UiCharacter.character_id` is the `EveCharacter` pk, not the EVE id -
  compare with `character__character_id`.
- AA's `open_api_provider` only knows its own operations; any other ESI call
  goes through `eos_tax.providers.esi` with the operation added to its
  `operations`.
- Celery task arguments are a contract with the running worker: a new task
  or keyword fails in a worker started before the change - restart it.
- Other apps read this one through `eos_tax/api.py`, a stable contract.
  eos-auth-monitor still imports `FLAGGED_PARTY`, `get_gm_page` and
  `get_stored_gm_report` from `eos_tax.db.gm_transactions` until it
  switches, checks `admin_view`, `gm_bots_access` and `basic_access`, and
  links GM Transactions with `?search="<main>"`: changing those breaks it.
  `gm_x_character_ids` and the page share the CEO scope (`_ceo_scope`) so
  they cannot drift apart.

Code:

- `payments._corporation_at` bisects with a float sentinel `(moment, inf)`:
  its periods must be `(start, corporation_id)` pairs; a name as second
  element raises a TypeError when two records start in the same second.
- A ModelForm writes the posted values into its instance at `is_valid()`:
  the settings fingerprint is taken before the form is built, or a changed
  threshold never recomputes anything.
- A DataTables `columns` option of another length than the header breaks
  the table: a new column on GM Transactions needs its entry in
  `gm-transactions.js` (`test_script_should_describe_every_column`).

Tests:

- The bots and GM views need stored lists: `EosTaxTestCase` patches
  `run_update_bot_reports.delay` and `run_update_gm_report.delay` to run in
  place, and `get_affiliations` to answer nobody. A test of the waiting
  state patches `delay` away and must `cache.clear()` in its cleanup - a
  lock left in the shared locmem cache shows "being calculated" to every
  later test. Feed a hand-made reading with `mock.patch.dict` on
  `eos_tax.db.bot_store.READINGS`.
- Every bots or GM page visit registers a progress run: a test counting
  `progress.get_runs()` clears the cache first, as `ProgressTestCase` does.
- `overdue_jobs` reads unpaid `MonthlyTax` rows: a test counting what
  `run_update_alliance` queues must not leave an unpaid row of an earlier
  month lying around.
- The overview shows outstanding rows only by default: a test about a row's
  markup requests `{"show": "all"}`.
- Static files are hashed in tests (`sri_static`): assert
  `"eos_tax/js/progress."`, never `progress.js`, and run `collectstatic`
  before a test that renders a new script.
- Script tests find the first match in the whole file: a new helper above
  the page start can trip the string-order tests - search from
  `DOMContentLoaded` on.
- A markup change reaches tests in other modules: grep the tests for the
  old markup.
- `TestGmCeo`'s `audit()` helper moves `corporation_id` only, not
  `corporation_name`.
- Make users once in `setUp`: `create_user` per login fails on the second
  call.

Sabotage checks:

- The guarded case must exist, or the test passes against the sabotage: a
  menu badge test needs a due row, a red-row test needs the character on
  that tab (`test_bots_gm.py` lowers thresholds for it).
- Sabotages run together can hide each other: run one whose test depends on
  another guard on its own. A fix with two guards needs a sabotage of both
  at once. A sabotage that does not compile proves nothing.

## Looking at a page without logging in

The dev server wants EVE SSO, which cannot be automated. Render the page with
the Django test client (`force_login`) or, for hand-made rows, `render()` in
a script fed to `manage.py shell` (`RequestFactory`, `SessionStore()`,
`FallbackStorage`); write it to a scratch file, symlink `static` to
`/var/www/myauth/static` next to it and serve the folder with
`python3 -m http.server` from WSL. Writes nothing to `aa_dev`.

- Strip `integrity` and `crossorigin`: Subresource Integrity fails silently
  for a cross-origin script.
- Append `?v=<timestamp>` to the app's own script URLs (dev static files are
  not hashed), or the browser serves the old version.
- Log in a seeded user with a main, e.g. `kaskade`; the superuser
  `allianceserver` has none and 302s to `/dashboard/`. The app is mounted
  at `/eos_tax/`.
- The bots tabs and GM Transactions need stored lists: run
  `store_bot_reports(year, month)` / `store_gm_report()` first.
- The browser pane opens a `file://` page only as a static snapshot - no
  script runs there.

## Committing

Commits and pushes only go through the user's personal skills `/commit`
and `/push`, never unasked; both read `## Release` above. While working on
a feature, run only the affected test modules - the full suite runs at
`/commit`.

The `CHANGELOG.md` is written along with every change, unasked. An entry says
what was wrong and why the fix is the fix, in the same voice as the rest of the
file.

## Editing files

Write patch scripts with the Write tool and run them by path. Do not build them
with shell heredocs: an apostrophe in `Corporation's` or a backtick in a
CHANGELOG entry gets executed by bash before Python ever sees the text, and it
corrupted a file that way once.

Every patch script asserts its anchor occurs exactly once before it replaces
anything, and prints what it changed.

For a small, unambiguous change the Edit tool is one step instead of two - use
it. The script is for multi-site edits and for anything with tricky quoting.

## Keeping a session cheap

Every request re-sends the whole conversation, so a long session costs several
times what the same work costs in a fresh one. Measured in this project: 72k
tokens per request at the start of a session, 900k before compaction.

- One session per topic. Start a new one when the subject changes.
- Run the affected test module while iterating; the full suite runs at
  `/commit`.
- Bundle the sabotage checks into one run per feature rather than per line.
- Take a browser screenshot only when something visible changed.
