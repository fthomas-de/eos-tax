# Change Log

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](http://keepachangelog.com/)
and this project adheres to [Semantic Versioning](http://semver.org/).

## [Unreleased]

## [0.4.32] - 2026-12-14

### Changed

- The "Last login" column of the Possibly banned tab shows the days since
  in brackets after the date, as GM Transactions already does. The tab
  is about how long a character has been gone, and the bare date left
  that sum to the reader. The column still sorts by the moment itself.

## [0.4.31] - 2026-11-26

### Added

- A read API for other apps, `eos_tax.api.gm_x_character_ids(*,
  corporation_id=None)`: the characters GM Transactions lists with the
  counterparty GM X, optionally only those a Corporation's CEO sees there.
  eos-auth-monitor built the whole GM page on every page view to take just
  these IDs - balances, logins, mains, histories and notes it threw away.
  The API reads the stored report and, for a CEO, the same scope the page
  applies, which both now share.

### Changed

- A logged-in user without the permission a page needs gets a 403, no
  longer the login page. The redirect sent someone who was logged in
  already back to a login that could only bring them here again, with no
  word of what was missing; a fetched endpoint swapped the login page into
  its answer. Only the settings write, the notes and the Recalculate
  buttons answered 403 before. eos-auth-monitor answers the same way, so
  the eos apps now agree. An anonymous visitor is still sent to the login,
  and a user without a main to the dashboard by Alliance Auth.

## [0.4.30] - 2026-11-19

### Changed

- GM Transactions shows a CEO (`basic_access`) whole accounts: every
  account with a character in the Corporation of the CEO's main now, with
  all its characters - a member's alt in another Corporation, and a
  visitor's main and other alts, in or outside the alliance - their GM
  bookings wherever and whenever made, their wallets below zero and their
  data of today. The page looked at single characters, so a visitor's
  main and a member's alt elsewhere never showed, although eos-spy-network
  and eos-auth-monitor give the CEO those accounts whole. An account with
  no character left in the Corporation keeps what 0.4.29 showed: the
  bookings made while in it, without the data of today. The CEO's own alt
  in another Corporation still opens nothing there.

## [0.4.29] - 2026-11-19

### Changed

- The overview and the menu badge show `basic_access` the Corporation of
  the main only, no longer that of every alt. A CEO with an alt as a plain
  member in another Corporation of the alliance saw that Corporation's
  amounts, payments and the names and ISK of its members without wallet
  audit - figures its own CEO never handed over. GM Transactions and
  eos-auth-monitor already went by the main alone; now all three agree.
- GM Transactions no longer shows a CEO where a member who left is today:
  for a character outside the CEO's Corporation now, listed for a booking
  made while in it, the wallet balance, the last login, the Corporation
  and the Alliance stay empty. The booking itself, the Corporation at the
  time, the main and the Corporations in the Alliance stay, as before.
  `admin_view` and `gm_bots_access` still see all of it.

### Fixed

- The Recalculate button on GM Transactions and the bots page is offered
  only to whom its endpoint lets through: `gm_bots_access`, or
  `admin_view` together with `manage_settings`. A CEO holding
  `manage_settings` beside `basic_access` alone saw the button, and the
  click met a login redirect.
- The README's permission table names `gm_bots_access` and says what
  `basic_access` and `admin_view` open since 0.4.27.

## [0.4.28] - 2026-11-17

### Added

- GM Transactions and the GM tab of the bots character page have a
  "Reason" column before "Description": the text the GM typed into the
  transfer, which the page did not show although corptools keeps it. It is
  searchable on GM Transactions. The GM job stores it with the rest of
  the booking, so a report stored before shows a dash until the next run
  or Recalculate; a booking without a reason shows an empty cell.

## [0.4.27] - 2026-11-17

### Changed

- GM Transactions opens to `basic_access` too - the CEOs - narrowed to the
  Corporation of their main: a character in it now, with every GM booking
  it has, and a booking made while the character was in it, even after it
  left. A wallet below zero has no moment to look back at, so it shows only
  for a member of today. The main's Corporation alone, not an alt's, so a
  CEO's alt in another Corporation opens no rows there. CEOs read the notes
  and the cleared ticks but cannot change them, and get no Recalculate
  button; the note and cleared endpoints already refused them with a 403.
  `admin_view` and `gm_bots_access` still see every row, also beside
  `basic_access`.

## [0.4.26] - 2026-11-16

### Changed

- "Possibly banned" has a "Found" column with the month of the finding and
  arrives sorted by it, newest first, each main by its newest character.
  The table only sorted by name, so a fresh ban sat wherever its main's
  name put it among months-old ones. The month is that of the newest GM X
  booking where there is one, else the newest month a list showed the
  character: a GM taking ISK is the firmer trace, so it wins even over a
  newer list month. Months only, since the lists know no finer date.
  Clicking "Found" sorts the mains and the characters inside them, and
  either it or "Main" orders the groups, never both at once.

## [0.4.25] - 2026-11-16

### Changed

- "Possibly banned" also lists a character with a booking with GM X in the
  stored GM report, whether or not one of the four lists ever showed it,
  once its last login is past the same number of days. A GM taking ISK off
  a character is a ban's usual trace, and a banned character that never
  ratted enough to be listed stayed invisible. GM X only, on either side
  of the description - a GM taking ISK back books "between GM X and
  <character>" - not EVE Central Bank and not a wallet below zero; a row
  ticked as cleared still counts. Such a character gets a red "GM" badge
  in "Listed in", linking to GM Transactions searched for its main, and
  the footer counts the GM X characters apart from the listed ones. The
  GM report stores no names, so these take theirs from Alliance Auth.

## [0.4.24] - 2026-11-13

### Added

- Simplified Chinese (`zh_Hans`), so eos-tax and eos-invoices ship the same
  languages. Every message is translated; EVE terms stay English as in the
  other six catalogues, and `ratter` is paraphrased as there. The jargon test
  now also rejects 赏金, 公司, 军团, 联盟, 原因, 钱包 and 角色. On a Chinese
  page the bare column titles Alliance, Character and Corporation still come
  out of Alliance Auth's own catalogue (所在联盟, 角色, 公司), exactly as
  German shows "Allianz": AA is first in `INSTALLED_APPS`. The language
  test checks "如何缴税？" rather than the translated "Overview", because
  eos-invoices translates that word the same way and the test passed without
  our catalogue. Machine-translated, not yet read by a native speaker.

## [0.4.23] - 2026-11-13

### Added

- A sixth bots tab, "Possibly banned", lists every character one of the
  four readings has shown in any stored month - the fallback list of a
  month nobody crossed a threshold included - whose last corptools login
  is at least 30 days ago, grouped by main. A bot that disappears after a
  month on the lists was probably banned, and nothing told a hunter so
  before. Each row names the months it was listed in, newest first, as
  links to that month's bots page, beside the Corporation of today, the
  age and the last login. A character without a known login is left out:
  that is the audit tab's finding. The days are a setting of their own
  (`possibly_banned_min_days`, migration 0037), deliberately without the
  `bot_` prefix - every `bot_` field is in the lists' fingerprint, and
  changing a filter applied at render would have recomputed every stored
  month.

## [0.4.22] - 2026-11-13

### Added

- A button beside every character name on the five bots tabs opens that
  character's information window in the reader's own EVE client, through
  ESI's `esi-ui.open_window.v1`, the way aa-srp does it. Before, a hunter
  had to copy the name and search for it in game. The client is chosen in
  a dropdown in the card header, beside Recalculate: it offers the
  reader's own characters that hold a token with that scope, and `+` adds
  one through EVE SSO. The choice is kept per user (`UiCharacter`,
  migration 0036), so it survives a new login and another browser. Every
  answer - opened, nothing chosen, token gone, client offline - is a line
  of text beside the dropdown; ESI answers an offline client and a dead
  token alike, so the text asks whether the character is logged in and
  the log keeps ESI's reason. Alliance Auth's own ESI client knows no UI
  operations, so the app has a small one of its own (`providers.py`).

## [0.4.21] - 2026-11-12

### Changed

- The two switches "previous month" and "running month" are gone
  (migration 0035): the task always calculates both, and the overview
  always shows both. A month that could be switched off only left rows
  nobody looked at any more. An instance that ran with one of them off
  gets rows and menu badge counts for the other month from the next run
  on. `LAST_MONTH` and `CURRENT_MONTH` in `local.py` are no longer read
  anywhere.
- The task also recalculates every unpaid row of the three months before
  the previous one. A row was looked at for the last time by the last run
  of the month after its own, so a transfer made on that month's last
  evening - imported after that run - was never found, and the row stayed
  unpaid although the ISK had arrived. Only a manual recalculation could
  settle it. Paid rows and excluded Corporations are left alone; the
  overview still lists the previous and the running month only.

### Fixed

- One transfer whose reason named two codes - two months of a
  Corporation, or two Corporations - counted in full for both rows: each
  row only asked whether its own code occurred in the reason. Both were
  marked paid, in green, for half the ISK. A transfer now counts only
  when its reason names this row's code and no other; words around the
  code, and several transfers with the same code, work as before. The
  same check stops a code from matching as the tail of a longer one
  (`198000001/9/2026` for `98000001/9/2026`). Rows already settled that
  way stay paid - paid is never taken back.
- The first calculation of a month never found its payment: the payment
  check read the amount owed off the stored row, and without a row it
  did not look at the journal at all. The task's next run made up for it
  in the two months it covers; any other month, recalculated once on the
  settings page, said "no payment found" and stayed unpaid. The first
  run now checks against the amount it is about to store.
- Two calculations of the same row at the same moment - the task and the
  recalculate button - could take "paid" back: both read the row unpaid,
  one saved the payment it found, the other saved its stale copy over
  it. The row is now locked from the read to the write.
- The bots page took any month from year 1 to 9998 from its address, and
  a month without stored lists queues the job and stores four lists - so
  every hand written `?month=` cost a job, a run on everybody's progress
  bar and four empty rows. Months before 2003 and months in the future
  now fall back to the running month, and the Recalculate button refuses
  them.
- Recalculating one Corporation accepted any id Alliance Auth knows, not
  only the Corporations the selection offers. A hand written id of a
  Corporation outside the taxed alliances got a row, which the admins'
  overview listed with a reason code and the menu badge counted as
  outstanding. Such an id is refused now.
- Corp Tax Changes kept what the static data export says an NPC pays for
  as long as the web worker lived - an empty answer included. Opened once
  before the export was loaded, a worker kept reporting that the page
  cannot run until it was restarted, while the next worker showed data;
  a newer export was not picked up either. The table is now kept for an
  hour, and an empty one not at all.
- Adding a rate in the Django admin with a day inside a month that
  already has one ended in a server error: the uniqueness check compared
  the day as typed, and saving then moved it onto the first of the
  month, where the database refused it. The day is now normalised before
  the check, so the form says the month is taken. The settings page was
  never affected - its month picker has no day.
- The Age column of the four bots lists was written by the job, so its
  unit came in the worker's language, not the reader's. It is now
  written when the page is read, from the days the job stores beside it
  - as GM Transactions and the audit tab already did.

## [0.4.20] - 2026-11-06

### Added

- GM Transactions takes its starting search from the address:
  `?search=%22Some%20Main%22` opens the page with `"Some Main"` already in
  the search box, so another page can link straight to one main's rows.
  It is the ordinary search, so it can be cleared in the box like any
  other. A main whose whole account has left still needs the alliance
  switch turned off, as before.

## [0.4.19] - 2026-11-06

### Added

- GM Transactions has a "Cleared" column, third after the note, to tick
  a row off once it has been looked into. A cleared row keeps its mark in
  "In the Alliance", but grey instead of red: the account is still in the
  alliance, it is just no longer a warning. Every row stayed red until
  now, so the rows already dealt with could not be told from the new
  ones. The tick needs a note - the note is what says why the row was
  cleared - so the box is greyed out without one, the server refuses it
  too, and emptying the note takes the tick with it (migration 0034, a
  `cleared` flag on the note). A new switch, "Hide cleared rows", off by
  default, hides them. The GM tab of the character page shows the tick
  read only. The red rows on the bots lists stay as they were.

## [0.4.18] - 2026-11-04

### Changed

- The badge for an amount paid in several transfers names the transfers
  in its tooltip, not only how many there were: "Sum of 3 payments:
  600.000.000 / 300.000.000 / 100.000.000 ISK", the largest first. With
  more than five only the five largest, "Sum of 7 payments, the 5
  largest: ...". The count alone sent a treasurer to the journal to find
  out whether one transfer was the right amount and the rest a mistake,
  or the amount was split on purpose. The payment check now stores the
  five largest transfers with the amount paid (migration 0033); rows
  checked before name the count alone until their next recalculation.

## [0.4.17] - 2026-11-04

### Changed

- The overview shows the amount owed and the amount paid in green also
  when one of several payments with the row's reason code was exactly
  the amount owed. Until now only the total counted, so a Corporation
  that paid the right amount and then sent a second transfer on top - a
  double payment, or a reason code pasted twice - read as unsettled, as
  if the right payment had never come in. The surplus badge still shows
  what came in on top. The payment check now stores whether such a
  payment was among them (migration 0032); rows checked before keep the
  old colour until their next recalculation.

## [0.4.16] - 2026-11-02

### Added

- GM Transactions has a copy button beside each character name, the same
  one the overview has for the Reason: looking a character up ingame
  means typing the name letter for letter, and the link on the name
  leads to the Character Audit, not to the clipboard. The clipboard
  script both pages share now lives in a file of its own instead of the
  overview's script.
- GM Transactions has a column "Last login" after "Age": the date of the
  character's last login, with the days since in brackets, sorted by the
  moment itself. It is read from corptools when the page loads, like the
  wallet balance, not from the GM job - a login after the job ran is the
  newer news. A character corptools never saw log in gets a dash.
- The bots pages have copy buttons too: beside every character name and
  every main name in the five lists, in the group headings and in the
  title of the character page. The button is one shared template now, so
  GM Transactions and the bots pages cannot drift apart.
- A row on the bots lists turns red when GM Transactions lists that
  character - a GM transaction in the GM job's report, or a wallet below
  zero right now, the same two sources that page reads. A bot that also
  had ISK moved by a GM is the case worth opening first, and until now
  it took a second page to notice. The tooltip of the row says why.
- The character page of the bots has a new tab "GM Transactions": every
  row GM Transactions lists for any character of the same Alliance Auth
  account, with date, character, Corporation at the time, amount, wallet
  balance, description and the note (read only). It is not limited to
  the month on screen - a GM booking belongs to no month - and loads
  when opened, like the other tabs. Before the GM job's first run it
  queues the job and waits for it.

## [0.4.15] - 2026-10-29

### Added

- A new permission `gm_bots_access` opens the bots lists and GM
  Transactions with everything on them - notes, both Recalculate buttons
  and the progress bar for those two jobs - and nothing else of the app.
  Until now hunting bots and GM bookings took `admin_view`, which also
  shows what every corporation owes, and the buttons took
  `manage_settings`, which also changes the rates. The app's navigation
  offers only the two pages, the overview the menu entry points at sends
  them on to the bots page instead of a login redirect, the menu entry
  shows no badge, and the progress bar leaves out the tax runs, which
  list every corporation; a tax run cannot be dismissed with it either.
  The Overview link now also needs `basic_access`, which its page always
  did.

## [0.4.14] - 2026-10-29

### Added

- GM Transactions has a switch above the table, on by default, that
  hides every row whose account has no character left in a taxed
  alliance - a GM booking or a wallet below zero of a player who is gone
  is rarely what the page is opened for. It goes by the "In the Alliance"
  column, as of the GM job's run: only a known "left" is hidden, a dash
  (the job did not know the character) stays shown. It filters in the
  browser, together with the counterparty boxes.

## [0.4.13] - 2026-10-29

### Added

- GM Transactions has a second column "Note": a button per row opens a
  popup with a text field, Save and Cancel, for a short note of up to 160
  characters. The note belongs to the row - one GM transaction, or the
  wallet row of a character below zero without one - not to the
  character, so two bookings of the same character carry their own. The
  saved note is the button's tooltip and is found by the search box.
  Anyone with `admin_view` may write one. Notes live in a table of their
  own (migration 0030), because the GM job replaces its report on every
  run. The note is someone's free text, so it is only ever handled as
  text: the server trims it, drops control and format characters (a
  right-to-left override would make the tooltip read backwards), refuses
  more than 160 characters and any row the page does not list, the
  template escapes it and the script never writes it as markup. An empty
  note removes it.

### Changed

- GM Transactions shows "Corporations in the Alliance" before "Alliance",
  and Amount and Wallet balance as whole ISK. The cents of a GM booking
  in the billions only made the column wider to read; the sort still uses
  the exact value.

## [0.4.12] - 2026-10-29

### Changed

- "In the Alliance" on GM Transactions now looks at the whole account, and
  marks it with a red exclamation mark instead of a green tick. A GM
  booking or a wallet below zero matters while the player is still with
  us, and a character that left says nothing about the main or the alts
  that stayed. So the mark shows when the character or any other
  character of the same Alliance Auth account was in a taxed alliance at
  the GM job's run, each judged as before by the newer of the two
  sources. A character nobody registered stands for itself. The column
  heading explains the mark in a tooltip. The job needs a run
  (Recalculate) before the column changes.

## [0.4.11] - 2026-10-29

### Added

- GM Transactions has a first column "In the Alliance", ticked for a
  character still in one of the taxed alliances when the GM job ran. The
  Alliance column only says where a character is when the page loads, and
  says nothing about whether that is one of ours. Two sources decide, and
  the newer one wins: Alliance Auth's character as of its last affiliation
  update, and the last record of the corptools corporation history - each
  misses a move the other has already seen. A Corporation that left the
  alliance counts as out, even though its tax rows keep it under
  "Corporations in the Alliance". A report stored before this column, or a
  character neither source knows, shows a dash rather than an empty cell,
  which would read as "left". The job needs a run (Recalculate) before the
  column fills.

### Changed

- GM Transactions starts with the Date and shows Age and Main right after
  the Character. Age and Main say who stands behind a character, and they
  were the sixth and seventh column, after four columns of Corporations
  and Alliance.

### Removed

- The "Transaction for" column on GM Transactions; it was not needed. The
  page still reads the character from the description to tell it from the
  counterparty, and the Description column still shows it.

## [0.4.10] - 2026-10-27

### Added

- The bots page and GM Transactions each have a Recalculate button that
  queues the job behind the page and nothing else. Until now the only way
  to get fresh lists was to wait for the tax task, which queues both along
  with a run for every Corporation, or to change a setting. The bots
  button recalculates the month on screen. It needs `manage_settings`, like
  the recalculation on the settings page; a job already waiting or running
  is not queued a second time, and the button says so.
- The bots and GM jobs show on the progress bar above every page, however
  they were started: by the button, the tax task, a settings change or the
  first visit to a month. Each is a single Celery job, so a bar of one would
  jump from nothing to done. Instead the bar lists the job's steps: the
  four readings for the bots lists, the journal search and the balances and
  ages for GM Transactions. The journal search is one query, so the bar
  stands still while it runs. When a step fails, the steps after it are
  marked skipped. Left waiting, they would keep the run open and the bar
  polling for an hour. If the broker refuses the job, the run comes off the
  bar and the lock is freed. Otherwise the button would answer "already
  being calculated" for fifteen minutes about a job that was never queued.
  Celery workers must be restarted on deploying, since both tasks take a
  new `run_id` argument.

### Changed

- The counterparty filter on GM Transactions marks "GM X" in red. When it
  occurs, its box is the only one ticked, so the page opens on those
  transactions; the other boxes stay one click away. The name must match
  exactly, so other GMs and "gm x" in other casing are not marked. Without
  it on the page every box is ticked, as before. The script now reads the
  ticked boxes the page sends and filters the table once on load. Before,
  it started from every box, so the unticked rows would have stayed visible
  until the first click.

## [0.4.9] - 2026-10-27

### Fixed

- The counterparty filter on GM Transactions offered the characters
  themselves as counterparties. It took whatever stood after the last
  " and " of the description, but a GM taking ISK back books "between GM X
  and <character>", the character second. The two sides are now told apart
  by name: the one that is a character Alliance Auth knows - every wallet
  owner is - is the character's, the other one the counterparty, so the
  filter only ever offers the GM side. "Transaction for" follows the same
  rule and names the character for those rows instead of the GM. A booking
  between two registered characters has no GM side and counts as "No
  counterparty".

## [0.4.8] - 2026-10-27

### Added

- GM Transactions shows each character's age, the same column the bots
  lists have: a GM moving ISK onto a character a few days old reads
  differently from one onto a veteran. The GM job counts it from Alliance
  Auth's birthday, for the characters with a transaction and the wallets
  below zero alike, so like the bots lists it is as old as the job's last
  run. It stores days, not text, so "2 y" / "5 mo" come out in the reader's
  language and the column sorts by days; a dash where Alliance Auth never
  had a birthday, and for a report stored before this version until the
  job runs again.
- Each character on GM Transactions links to its corptools Character
  Audit, the account and wallet data the page is built from.
- GM Transactions filters by counterparty: a checkbox for every second
  party the page's descriptions name - "GM X", "EVE Central Bank", "Secure
  Commerce Commission" or whatever else a GM booked against - each with
  its row count, plus one for the rows that name none (a wallet below zero
  without a transaction). Read off the rows rather than a fixed list,
  because a GM may book against any name and a box nobody can tick is no
  use. The filter runs in the browser over the table already loaded; with
  only one counterparty on the page there is nothing to filter and no box.
- GM Transactions has a column "Corporation at the time", in red: the
  Corporation the character was in when the GM moved the ISK, which is
  often not where it sits today. Looked up in corptools' corporation
  history with the same rule the tax calculation uses - the membership
  that started last at or before the transaction - and shown whether or
  not that Corporation is in the alliance. A dash for a wallet below zero
  without a transaction, and for a transaction older than the history.

## [0.4.7] - 2026-10-27

### Added

- A new page "GM Transactions" (admins only): every character with a GM
  transaction in their own wallet journal - a description starting with
  "GM [", as in "GM [16519715] issued transaction between <character> and
  GM X" or "... and EVE Central Bank" - and every character whose wallet
  is below zero right now. One row per transaction with its amount, date,
  the character it names and the description; a character below zero
  without one gets a row of its own after them, deepest wallet first.
  Each row shows the current Corporation and Alliance, the main, the
  current wallet balance and the character's Corporations inside the
  configured alliances - those Alliance Auth puts there today plus every
  Corporation with a tax row, so a Corporation that has left since still
  counts. Finding the transactions reads every description of every
  character journal, which no index serves, so a Celery job does it
  (`run_update_gm_report`, stored in `GmReport`, migration 0029) with the
  tax job, and a page that finds nothing stored queues it and reloads
  itself every 20 seconds. Balances, mains and Corporations are read when
  the page loads, so they are never older than the page. An empty
  `context_id` or `context_id_type` is not a criterion: it is also how
  market tax, broker fees, donations and clone fees are booked.

### Changed

- The "Without current audit" tab of the bots page sorts. Its mains are
  listed by name instead of strongest first - the list is worked through
  main by main, and a name is where a reader looks one up - and the Main
  heading turns that order round. Every other heading sorts the characters
  inside each main, so a main's characters stay together under it; the
  badge columns sort by what they mean (no audit before not current,
  strong before unremarkable, most tabs last), Age by days with unknown
  ages at the bottom. Its own few lines in `bots.js` rather than
  DataTables, which sorts rows only and would scatter the groups -
  Alliance Auth ships no RowGroup extension for it. The rows of the four
  lists now carry `age_days` beside the written age; lists stored before
  that sort their ages as unknown until recomputed.

## [0.4.6] - 2026-10-27

### Added

- A fifth tab on the bots page, "Without current audit": the mains with at
  least one character on the other four tabs whose corptools audit is
  missing or no longer current (corptools' own `active` flag). Only the
  characters those tabs show are checked - their first ten mains, or the
  fallback list - because that is the list a reader acts on, and an alt
  that never ratted says nothing about the month. Every such main is
  listed, not the first ten; each character names the tabs that listed
  it, with a link back to them, and the strongest of their assessments.
  Characters Alliance Auth does not know count as without audit and stay
  a group of their own. It picks its characters out of the stored lists
  (see below) and reads the audit state live, so a renewed token shows at
  once; the character page does not get it.

### Changed

- The four lists of the bots page are computed by a Celery job and stored
  (`BotReport`, migration 0028) instead of while the page loads. On the
  live journal "Hours per day" took about thirty seconds and "Unbroken
  runs" ten, every visit. The job runs with the tax job for the same
  months, and again for the previous and the running month whenever a
  save changes a bot threshold, the taxed types, the alliances or the
  blacklist. Each list carries a fingerprint of those settings; one
  computed under other values, or a month never computed, queues the job
  (once per month at a time) and the tab says it is being calculated and
  asks again by itself every twenty seconds. Every list says when it was
  computed. Only what a tab shows is stored - the groups and their
  figures - not every scored character of the month.
- **After upgrading, restart the Celery workers** - the new task is unknown
  to a worker started before it.

## [0.4.5] - 2026-10-26

### Security

- `admin_view` ("Can view all data") also saved the settings, recalculated
  months and took finished runs off the progress bar, so a user meant to
  only read every figure could change the tax rates, the blacklist and the
  thresholds behind them, and rewrite the stored months. The three writes
  now need the new permission `manage_settings` (migration 0027), checked
  in the views themselves, not only by hiding their buttons. With
  `admin_view` alone the settings page is read only: disabled fields, no
  empty rate row, no Remove, Save or Recalculate, and no Dismiss on the
  progress bar.
- **After upgrading, give `eos_tax.manage_settings` to everyone who should
  still change the settings** - until then only superusers can.

## [0.4.4] - 2026-10-13

### Fixed

- The introductions of the tabs "Unbroken runs", "Against the Corporation"
  and "Off the Corporation clock" on the bots page were never shown. They
  sat in the empty tab panes, and the tab replaces the whole pane with what
  it loads. Each fragment now carries its own introduction.

### Changed

- Less code for the same pages, no change in behaviour:
  - "Against the Corporation" and "Off the Corporation clock" build their
    list through one function: both passes, the purged yardstick, the
    fallback and the shared figures. Each keeps its own rows, threshold
    and settings. The yardstick with its fallback to the plain one was
    written out four times and is one helper now, used by the lists and
    the character page alike.
  - The tab strip of the bots and the character page, and the Character,
    Corporation, Main and Age cells of the three fetched tabs, are one
    include each instead of two and three copies.
  - The payment instructions are included by the overview only, instead of
    by every page with six pages switching them off again.
  - The holding Corporation for the payment instructions is found in one
    query instead of one per Corporation of the user. A test now covers
    who must not be shown it.
  - A tax row is written through one path whether it exists or not; a new
    row starts from the model defaults, which is what the separate create
    call spelled out field by field.
  - Removed: a Main lookup on the hours tab that grouping overwrote anyway,
    and a year list the corporation tax detail page computed and never
    showed - one query less per page view.

## [0.4.3] - 2026-10-13

### Changed

- "Characters without wallet audit" no longer lists a character who has
  left the Corporation since. Nobody can ask a former member to add a
  wallet, so they only buried the ones that can still be chased. Their
  current corporation comes from ESI's character affiliation - these
  characters have no audit, so corptools has no history for them, and
  Alliance Auth only knows the registered ones. What they earned while a
  member still counts towards the month. A character ESI does not answer
  for stays listed, and an ESI outage keeps everyone listed rather than
  failing the recalculation. The recalculate log says how many were left
  out. A month already calculated is cleaned up on its next recalculation.
- A test now covers a member who left and came back: what was earned in
  the other corporation in between does not count. The calculation
  already worked that way since 0.3.15.

## [0.4.2] - 2026-10-08

### Changed

- "Amount to pay in ISK" names what it is a share of: its tooltip shows
  the bounties earned in total that month, before any corp tax. A
  surprising amount could only be checked against the recalculate log
  before. Rows written before the gross was stored keep the bare figure.
- An "Amount paid in ISK" made up of several payments carries a badge with
  their number ("Sum of 3 payments" in its tooltip), in place of the small
  grey "in 3 payments" line under the amount, which was easy to read past.

## [0.4.1] - 2026-10-08

### Changed

- The overview filters by state: Outstanding, Paid, In progress or All,
  in place of "Outstanding only" and "Including paid". Outstanding used to
  mean every unpaid row, the running month included, so a month that
  cannot be transferred yet and whose amount still grows sat between the
  ones that can be collected now. Outstanding is now unpaid and payable,
  In progress the month before its reason code appears (the second of the
  following month, the same rule as the reason code), and a paid row
  counts as paid whatever its month. The page still opens on
  Outstanding; each filter asks the server for its rows (`?show=`), and the
  old `?paid=1` link still shows everything, so a bookmark of it keeps
  working.
- The Reason of a month in progress says "Not shown while in progress",
  the words eos-invoices uses, instead of an empty cell that read like a
  missing code.

## [0.4.0] - 2026-10-08

### Added

- A progress bar above every page of the app, for admins, showing each
  recalculation that is running: the periodic task's as well as the
  settings page's, for every Corporation or for one. Until now the
  settings page said "queued for 30 corporations" and nothing after that,
  and the periodic task was not visible at all. Each run has a bar with
  how many of its Corporations and months are done, and a list of them with
  their state (waiting, running, done, skipped with its reason, failed with
  the error). A finished run stays with a "Reload" button instead of
  reloading the page by itself, which could throw away an unsaved settings
  form. A run with a failed job stays until somebody dismisses it.
  The state is kept in the cache, not the database, with one key per job,
  so parallel workers finishing at the same moment cannot overwrite each
  other's state. A run that stops moving, for example because a worker
  crashed, expires after an hour.
- `run_update_corporation` takes an optional `run_id`. A subtask queued by
  the previous version still runs, just without a bar. **A running Celery
  worker has to be restarted** before the new version queues anything: the
  old code rejects the new argument.

### Changed

- The pages add their scripts in `{% block eos_tax_javascript %}` instead of
  overriding `extra_javascript`, the same split as `eos_tax_css`. Otherwise
  every page would have dropped the progress bar's script without anyone
  noticing.
- Tests use a local memory cache instead of the instance's Redis. A test
  that queued a run would otherwise have shown it on the dev server's pages
  for an hour.

## [0.3.18] - 2026-10-08

### Added

- Setting "Smallest payment difference worth flagging", 10 million ISK by
  default. The `+`/`-` badges next to "Amount paid in ISK" flagged every
  difference down to a single ISK, so a payment a few ISK off for rounding
  looked as much like a problem as one short by a hundred million. A
  difference below the setting now shows the amount without a badge; at 0
  every difference is flagged as before, an exact payment never is.
  Migration 0026 (`TaxConfiguration.paid_difference_min_millions`).

## [0.3.17] - 2026-10-08

### Added

- The Paid tick in the overview has a tooltip with when the payment was
  made and when eos-tax recorded it. The transfer date is the journal date of
  the transfer that settled the month - the one of exactly the amount owed,
  or the one that brought the payments up to it, not a later one that only
  paid too much. "Recorded as paid" is stamped by the run that first marks
  the row paid and never moved after that. Both are kept like the amount
  paid: a later check that finds nothing does not take them back. Migration
  0025 (`MonthlyTax.paid_at`, `paid_recorded_at`). Rows paid before it get
  their transfer date on the next run - paid rows are looked up again
  anyway - but no recorded time, which cannot be reconstructed.

### Changed

- Without reason codes the earliest transfer of the exact amount now counts.
  The lookup took whichever the database returned first, which did not
  matter while only the amount was kept.

## [0.3.16] - 2026-10-08

### Changed

- The over- and underpayment badges in "Amount paid in ISK" only show with
  `admin_view`. They are the collector's question; a member reads whether a
  month is settled from the Paid column and saw a red minus figure next to
  their own transfer without anything they could do about it.
- "Characters without wallet audit" is one badge per row - the number of
  characters - with their names and gross in its tooltip. A name per line
  made every affected row several lines tall and pushed the table wide.

## [0.3.15] - 2026-10-08

### Fixed

- Untaxed member wallet entries only count while the character was in the
  Corporation. The member wallet reconciliation tied an untaxed payout to a
  Corporation through the character's current corporation, so a new
  member's bounties from their previous corporation - an NPC corp, or one
  at 0% - were added as untaxed income of the one they had just joined, and
  a member who had left lost their untaxed weeks to nobody. The
  character's corporation history in corptools now decides: an untaxed
  entry counts if the character was in the Corporation at that moment. A
  character without a history counts nothing, so nothing from a previous
  corporation slips in while corptools has not pulled it yet. A payout the
  Corporation taxed still counts on its own - the tax is proof of
  membership. The recalculate log shows how many entries were left out.

## [0.3.14] - 2026-10-08

### Added

- The overview has a column "Characters without wallet audit" (migration
  0023). A character whose bounties reach the corporation wallet but no
  member wallet is invisible for any stretch at 0% ingame tax, so the
  member wallet reconciliation below can only be as complete as the audits
  behind it. Every recalculation stores, per Corporation and month, the
  characters whose unmatched slices back out to at least the configured
  income - "Income that needs a wallet audit" on the settings page, 100
  million ISK by default - highest earner first, with their gross. The list
  is replaced on every run, so a character drops off once their wallet
  arrives. The recalculate log lists them as well. Same permissions as the
  rows they sit in.
- "Amount to pay" and "Amount paid" turn green on the overview when they
  agree to the ISK, so a settled row reads as settled without comparing
  digits. Nothing paid yet is not a match, even though the difference is 0.
- The overview has a column "Calculation time" (migration 0024): how long
  the last calculation of that Corporation's month took, journals,
  reconciliation and payment check together. Reading the member wallets
  made the calculation heavier, and this shows which Corporation it is
  heavy for. A calculation that finds nothing keeps the time of the last
  one that did; rows from before the column show nothing and sort last.

### Fixed

- A Corporation at 0% ingame tax owed the alliance nothing. The amount was
  backed out of the corporation wallet, which only holds the corporation's
  slice of each bounty - at 0% there is no slice and no row, so a whole
  month at 0% produced no tax row at all, and a week at 0% simply vanished
  from the month's total. A rate switched to 0% mid-month was worse still:
  the slices from before the switch were divided by the current 0%, which
  counted each slice as the whole bounty. `update_corp` now reconciles the
  corporation wallet with the member wallets corptools collects. A member
  payout and its slice are matched by character, second, system, kill list
  and type and counted once, at the member's exact gross. A taxed member
  payout the exact key misses still takes the nearest slice of the same
  character, type and amount within an hour - a taxed payout always left a
  slice, and counting it as added would count it twice. A member payout
  without a slice - the untaxed stretch - is added; a slice without a
  member payout (a character without a corptools audit) is backed out with
  the rate measured on the matched payout nearest in time, the current rate
  only when there is none. The result is stored as `MonthlyTax.gross_income`
  (migration 0022) and the amount owed is worked out from it; the
  statistics read it too. The recalculate log lists the member entries,
  how many were matched, what was added and any slice no rate was known
  for. Untaxed payouts without a tax receiver are tied to the Corporation
  through the member's current corporation.

## [0.3.13] - 2026-10-08

### Fixed

- A Corporation at 0% ingame tax was refused by the recalculation as "no
  ingame tax rate on file yet - it has never been pulled from ESI". It had
  been pulled; Alliance Auth stores `tax_rate if tax_rate else None` on every
  refresh, so 0% becomes no rate at all the first time it updates. When
  Alliance Auth has no rate, `update_corp` now asks ESI itself, which always
  sends the field, and the recalculate log marks a rate read that way. The
  answer is not written back to `EveCorporationInfo` - that row belongs to
  Alliance Auth, and its next refresh would empty it again. Only when ESI
  cannot be reached is the Corporation still skipped, and the message now
  says that instead of claiming it was never pulled.

## [0.3.12] - 2026-10-08

### Added

- The overview has an "Amount paid in ISK" column next to the amount owed
  (migration 0021). A transfer of more than was owed used to pass as paid
  and nothing else; now the column shows what came in, with a `+` badge for
  the surplus, a `-` badge for what is still missing and "in n payments"
  when it took more than one. Hidden on phones like the two rate columns.
- The recalculate log on the settings page says how the payment was found -
  one transfer of exactly the amount owed, or several that only add up to
  it - lists the transfers when there are several, and how much too much or
  too little came in.

### Changed

- With *Match by Reason* switched on, every transfer carrying the reason
  code counts now, not only one that covers the amount on its own. The
  check looks for a single transfer of exactly the amount owed first and
  adds them all up only when none fits, so a corporation can pay in parts,
  and paying twice shows up as paid too much. A transfer seen from both
  sides - income in the holding's journal, an expense in the payer's, when
  corptools has a token for both - is added up from one side only, the
  fuller one; over both it would read as paid twice. Without *Match by
  Reason* nothing changes: only the exact amount can be told to belong to a
  corporation, and that is still all that counts.
- A row already marked paid is looked up in the journal again on every
  run. Its flag still never goes back, but a second transfer after the
  first one settled it reaches the row, and rows paid before 0021 get their
  amount on the next run instead of from a backfill. Months outside the
  task's range fill in on their next recalculation.

## [0.3.11] - 2026-10-01

### Changed

- Test users are created without a password. Every test logs in with
  `force_login`, so the password was never checked, but hashing it with
  Django's PBKDF2 cost about 0.2 seconds per user - roughly 70 of the 88
  seconds the suite spent running its tests. It now runs them in about 20.

## [0.3.10] - 2026-10-01

### Added

- "Hours per day" on the bots page has an "Average day (hours)" column next
  to the busiest day: the active hours of the month divided by the days the
  character was active at all, not by the days of the month. One long day
  and a month of long days had the same busiest day; the average tells them
  apart.

### Changed

- On all four tabs of the bots page a main with a single character on the
  list gets the same heading row as a main with several. Without it the row
  sat at the left edge directly under the indented characters of the group
  above and read as one more of them.
- The overview table opens sorted by Month, then Corporation, and by nothing
  else. It used to sort on Reason and Paid first, which grouped the rows by
  payment state instead of by month.

### Fixed

- Five tests about last month's payment failed on the first of every
  month: the menu badge count, the reason's copy button, two counts of open
  payments and the overview's sort order. Nothing is payable on the first,
  on purpose - the closed month's last journal entries are still arriving -
  but these tests took last month from the real date and expected it to be
  due. They now move the payable rule's clock to the 15th of the running
  month. Only the day moves, so the month the tests build their rows for is
  still the one the app reads. The test that hides the badge once everything
  is paid had passed on the first for the wrong reason: nothing was due that
  day anyway.

## [0.3.9] - 2026-09-28

## [0.3.8] - 2026-09-25

### Added

- The holding corporation's name on the payment help ("Search for: ...")
  has a copy button now, next to the ones the overview table already offers
  for the reason. It has to reach an ingame search box the same way the
  reason and the ISK amount do.

### Removed

- The DEBUG line under "Search for" on the payment help ("This should say
  Invidia Administrative - if not tell Nah Vi in Discord"). The name is now
  copied straight from the app's own configuration instead of retyped, so
  there is nothing left for that line to catch.

### Changed

- The catalogue tests in `test_translations.py` carry the tag
  `translations`, so the suite runs without them (`--exclude-tag
  translations`) and they run on their own (`--tag translations`). Between
  commits the catalogues describe the last commit, not the code, and the full
  run was red for that reason alone - a known red that only teaches everybody
  to ignore the suite.

## [0.3.7] - 2026-09-25

### Added

- "Off the Corporation clock" has a new threshold, *Least concentrated day
  with a middle* (migration 0020, default 12). A day spread evenly round the
  clock has no middle: the average of 24 equal hours is a direction of
  nearly zero length whose angle is rounding noise, and a single extra payout
  at 03:00 dragged it there - so a round the clock script got a random
  distance to its Corporation. Below the threshold, for the character or the
  rest of their Corporation, the character is now left out of the reading,
  and the character page says which of the two days had no middle. The help
  text gives the reference values: a day spread evenly over twelve hours is
  64, over sixteen 42, over twenty 19.
- `eos_tax/static/eos_tax/css/eos_tax.css`, loaded on every page through
  `sri_static`. The rules used to sit in `<style>` blocks of four templates,
  the chart frame among them three times at 360, 380 and 360 pixels; it is
  one height now.

### Changed

- The day threshold on "Hours per day" counts once it is reached, not only
  once it is passed. A character on exactly the threshold was left out of the
  list, then shown in the fallback of those who did not make it - marked
  strong, because the colouring already counted the threshold itself. The
  settings help text and the line above the list say "at least" now.
- A character who moved Corporations during the month counts with the last
  one, in all three Corporation readings. The Corporation used to be that of
  whichever journal row the unordered query happened to return first, so it
  could change from one page load to the next. Payouts without a second
  party are dropped here as well, the way the hour thresholds already did.
- The overview title shows the rate of the month its rows are for, with one
  decimal where there is one: 7.5 % used to read as 8 %, and it was the
  running month's rate over a table of the previous month.
- Page header, navigation and badges use Alliance Auth's own parts: the page
  title is `framework/header/page-header.html` with the version as its
  subtitle, the navbar entries are `nav-link {% navactive %}` the way
  groupmanagement writes them, without colours of our own, and the four bot
  tables render their assessment through `partials/bot-level-badge.html`
  instead of four inline copies of it.
- Corporation and Character are lower case in running text - "the rest of
  their corporation" - and keep their capital in headings, tab names and
  column titles. EVE terms stay English in every language as before; the
  README said Character was translated in running text, which was never true.
- "Payed" reads "Paid", "Isk" reads "ISK", and the counts that had no
  singular get one ("1 hits", "1 entries", "across 1 systems").
- The empty state of the two Corporation readings no longer blames the
  Corporations whatever the cause; it names both floors a character has to
  pass, and on the clock reading the middle it needs.
- "N of M measured" puts listed characters over measured characters. It
  used to put mains over characters, so 14 listed characters in 9 mains read
  "9 of 40".
- The month form on the bots and character pages keeps the open tab; a new
  month used to drop the reader back onto the first one.
- `testauth` names a database of its own instead of `aa_dev`, whose
  corptools data cannot be fetched again - one `migrate` with these settings
  would have gone there. `runtests.py` hands over the actual command line
  (it passed the `None` that `list.insert` returns and only worked because
  Django then reads `sys.argv` itself), `tox.ini` installs the MySQL driver
  testauth needs, and `.coveragerc` measures `eos_tax` instead of the
  example plugin's placeholder, which measured nothing.
- `pyproject.toml` names django-solo and python-dateutil, which the app
  imports directly, has a description of its own, and pylint's ignore
  patterns are a list and a working regex - both matched nothing before.

### Fixed

- Unbroken runs: an interruption beyond the allowance started the run from
  scratch and threw away everything since the previous interruption. With one
  interruption allowed, 2 + 15 + 15 ticks came out as 17 instead of 30. The
  run now gives up its oldest interruption and keeps the rest, so the list
  can show characters it missed before.
- The amount owed is rounded instead of cut off. The percentages are floats,
  0.07 * 100 is 7.000000000000001, and 7M ISK at 7 % corp tax and 10 %
  alliance tax came out as 9,999,999 instead of 10,000,000. The corp rate in
  the recalculate log is rounded to two decimals for the same reason. A row is
  only rewritten on its next calculation; one already marked paid stays paid.
- A month whose alliance tax rate is 0 no longer gets a row. A 0 ISK row can
  never be matched by a payment, so it sat in the menu badge as outstanding
  for good. An existing row is left alone - it may already carry a payment.
- A row once marked paid can no longer be taken back by a later write.
  `set_corp_tax` only ever adds the flag now; the recalculation already read
  it back before writing, and the rule now holds for any caller.
- The middle of a day was half an hour early: an hour bucket stood for its
  start, so payouts between 14:00 and 14:59 averaged to 14:00. It stands for
  its middle now. Distances between two days did not change.
- The statistics chart printed 480 M as "0 B" and put "2 B" on the axis twice
  for 1.5 B and 2 B. Figures get as many decimals as it takes to tell them
  apart, and millions below a billion.
- The line styles the README promises past eight Corporations never
  appeared: the palette had one colour per Corporation, so the style index
  was always 0. Eight colours, then the next line style; the palette only
  grows once all three styles are used.
- Recalculate refused nothing: year 10000 raised a 500, and "All" queued one
  failing Celery subtask per Corporation. The month picker of the bot pages
  took 9999-12 the same way. Both are range checked now.
- The rate chart on a tax change used Darkly's `--bs-primary` untrimmed and
  without a fallback, the contrast fault `bot-charts.js` had already fixed.
- `?tab=` went into `querySelector` unchecked, so a quote in a hand edited
  url threw and stopped the rest of the page's script.
- The payment instructions said to copy the amount "for the current month";
  it is the previous month that is paid, as step 4a says itself.

### Removed

- Dead code: two unused imports in `views.py`, one in `db/bots.py`,
  `palette._hue`, the `_grouped`/`_level` aliases in `bot_signals.py`, a
  commented out example in `payments.py`, the `color_light`/`color_dark` pair
  that always held the same colour (now `color`), and two empty template
  blocks.

### Tests

- Several assertions could not fail. The overview tests asserted a
  Corporation name against the whole page, and Alliance Auth's sidebar prints
  the user's own Corporation before the content, so the sort test passed in
  any order; they read the table now. Others searched a sentence the template
  writes differently, a word the input field repeats anyway, a level that is
  always one of three, a class the fast case has as well, and the page's own
  card title in place of the navigation.
- New tests for every fix above, each checked against the broken code.
- `TestLevels` moved to `test_shared.py`, next to what it tests; the empty
  `test_module.py` from the example plugin is gone. The fixture threshold
  `MIN_DAYS` is 2, so the fixtures keep meaning what they did under the new
  "at least" rule.

### Translations

- All six catalogues (`de`, `es`, `fr_FR`, `it_IT`, `ko_KR`, `ru`) caught up
  with every English change above: Payed/Isk, the plural forms, the lower
  case corporation/character in running text, the new clock threshold and
  its messages, the two empty states of the Corporation readings, and the
  payment instructions. Nothing left fuzzy or empty, `msgfmt --check` clean,
  `.mo` newer than `.po`.
- Five older entries still used the local word for Character (`Charakter`,
  `personaje`, `personnage`, `personaggio`, `캐릭터`, `персонаж`) instead of
  the English EVE-jargon term the rest of the app settled on: the
  character-jump search box and its two messages, and the run-length
  threshold's help text. Fixed in all six languages; `TestEveJargon` now
  checks Character alongside the other jargon terms.
- German still said "in den Settings" in one place, and this round's new
  strings repeated it five more times, although the Settings tab itself is
  translated ("Einstellungen") in every catalogue. All six now name the tab
  the way each language already names it (Einstellungen/Ajustes/Paramètres/
  Impostazioni/설정/Настройки) instead of keeping the English word.

## [0.3.6] - 2026-09-24

### Added

- The overview is Outstanding only by default now, modelled on the same
  toggle in eos-invoices: a corp officer lands on what still needs
  collecting, not a history of what already came in. "Including paid" brings
  every row back with a link (`?paid=1`), not a client side DataTables
  re-filter - a paid row the server never sent cannot be un-hidden without
  asking it again anyway. The empty state now tells "nothing outstanding"
  (every row is paid) apart from "no tax data" (nothing was calculated for
  the selected months at all), which used to be the same message.

## [0.3.5] - 2026-09-24

### Added

- `MonthlyTax.amount_to_pay`: the ISK figure a reader copies and pays ingame,
  stored on the row next to the three values it is worked out from.
  `set_corp_tax` works it out itself from the `tax_value`, `tax_percentage`
  and `alliance_tax_rate` it writes anyway, so the four can never disagree -
  taking it as an argument with a default of 0 meant a caller that forgot it
  stored "nothing owed" for every Corporation, and no test noticed.
- Migration `0019` works the figure out for every existing row. A row without
  a stored rate gets the rate the overview used to fall back to - the
  schedule for its month, else the base rate - so no amount owed changes. A
  row with month or year 0, the model defaults, takes the base rate instead
  of crashing: on MariaDB a crash there leaves the column added and the
  migration unrecorded, and the next `migrate` fails on the duplicate column.
- Restart the Celery workers together with the web process after migrating.
  A worker still on the old code writes rows without the field.
- The settings page splits Taxation and Bots into a Tax and a Bot tab. The two
  used to share one long scroll with nothing between a taxed journal type and
  a bot-detection threshold - the same problem the four bot readings already
  solved for themselves with cards, just one level up. A field error reopens
  the tab it belongs to; a tax error keeps the default Tax tab open even when
  a bot field also failed, since the two forms ride in the same POST and
  plain tabs cannot show both panes' errors at once.
- A Recalculate control on the Tax tab, next to a Corporation picker and a
  month and year: runs `update_corp` again outside the periodic task, for a
  journal that just finished importing or a rate that was just corrected.
  Picking one Corporation runs it immediately and shows the arithmetic behind
  its figure - every tax type's own sum, the total, the corp's ingame rate,
  the gross PvE income that rate is backed out of, the alliance rate applied,
  and the amount owed. Picking "All" queues every configured Corporation the
  same way the periodic task queues them, rather than running dozens
  synchronously and timing the request out.
- `update_corp` returns the steps its result is built from instead of nothing,
  with `"ok": False` and a machine readable `"reason"` for the three cases it
  already logged and gave up on - an unknown Corporation, one with no ingame
  tax rate on file, or a month with no journal entries of the configured tax
  types. The recalculate control is what reads this now; the periodic task,
  its only other caller, still ignores the return value.
- `set_corp_tax` returns the `amount_to_pay` it already works out, so a caller
  that wants the figure - the recalculate control does - does not have to
  work it out a second time and risk disagreeing with what was stored.

### Changed

- The overview, the yearly statistics chart and `corp_has_payed`'s payment
  matching all read `amount_to_pay` straight off the row instead of calling
  `get_amount_to_pay()` on every request, so the page, the chart and the
  payment check cannot disagree by a rounding step. It is not frozen for good:
  the task recalculates the previous and the running month on every run, the
  way it always rewrote their `alliance_tax_rate`; a month is fixed once it
  leaves that window.

### Fixed

- `test_should_keep_the_checkbox_lists_compact` failed on every run. The
  widget now writes `class=""` before `id`, and the test looked for a literal
  `<div id="...`; the id and the styling hooked onto it were fine all along.
  It matches the id wherever it sits in the tag now. A suite that is always
  red hides the one failure that matters.
- `TestFormatAge` failed when it ran after a test that had requested a page
  in German: the active language is per thread and nothing switched it back.
  It pins English for itself.

## [0.3.4] - 2026-09-14

### Added

- Every character list, and the Character page itself, now shows how old the
  character is - Alliance Auth's own `birthday`, one unit rather than a
  calendar (`format_age`). A character ratting round the clock a week after
  creation is worth noticing on sight, not after a lookup. Empty rather than
  a placeholder when Alliance Auth never had a birthday for a character at
  all, the same as an unregistered Main.

## [0.3.3] - 2026-09-14

### Added

- The Character page links to zKillboard and to corptools' own Character
  Audit for the character on screen - kills and losses, and the account and
  wallet data this whole page is built from, neither of which eos_tax shows
  itself.

### Changed

- The four bot readings on the settings page now sit in their own card each,
  rather than under a plain heading. Their field names alone do not say which
  reading they belong to - `bot_run_min_ticks` a few lines above
  `bot_rhythm_min_payouts` above `bot_clock_min_payouts` - and the thresholds
  are deliberately not shared between readings, so a value meant for one
  ending up under another by mistake is exactly the fault a heading alone
  does not stop a reader from making.

## [0.3.2] - 2026-09-14

### Changed

- The six catalogues carry the texts 0.3.1 added. No code changed in this
  release; it was written down only now, from the commit that raised the
  version, when the changelog was put back in order.

## [0.3.1] - 2026-09-14

### Fixed

- The character switcher's cold fallback - opened from a bookmark or the
  search box, without a list behind it - listed every character Alliance Auth
  knows on the account, whether or not it ever ratted. `alts_of` now takes
  the selected month and keeps only characters with a taxed transaction in
  it, the same definition every other reading of the month uses. A main with
  five alts and one ratter used to offer four names worth nothing to click.
- All four fallback lists - the ten longest days, and the three signals'
  "nothing crossed the threshold" lists - capped themselves to ten rows
  before grouping by main, not ten mains. Two alts of one account near the
  top of the ranking cost two of those ten slots for a single main, and
  pushed an eleventh row - a main of its own - out before grouping ever saw
  it; the page then showed nine mains where ten were possible. The new
  `group_limited_rows` groups first and cuts the groups instead, the way the
  primary, over-threshold lists already did.

## [0.3.0] - 2026-09-14

### Added

- `docs/HANDOVER.md` says where the work currently stands - release state,
  the two things about the bots page that are not obvious from the code, the
  seeded test data and how to remove it, and how to look at a page without
  logging in through EVE SSO. It says outright that it goes stale and that the
  code wins any disagreement.
- `CLAUDE.md` collects what working on this app has taught: where the
  instance and the virtualenv live, the commands, that `--keepdb` does not
  migrate the parallel clones, that the dev database cannot be refetched, the
  comment style, the rule that every new test is checked against the broken
  version, the six catalogues and the fuzzy-entry trap, and that the user
  commits. It was scattered across a working session before, which meant it
  was lost the moment that session ended.
- The two Corporation comparisons leave the characters they already call bots
  out of the yardstick. A script with volume is part of its own Corporation's
  day, and that Corporation is what everybody there is measured against - so
  the loudest one in a Corporation makes every other member look ordinary,
  itself included. Moving one seeded character into a real Corporation cost
  every other member of it about fifteen percentage points, which is how the
  fault was found. The reading runs twice now: once to see who is flat, once
  against what is left without them. In the journal that lifted the flagged
  characters from 25-59 to 50-83 points apart.
- Two passes and not a fixed point, on purpose: taking the flat characters out
  makes the Corporation look more concentrated, which flags more characters,
  which flattens it further. Where that ends is a property of the iteration
  and not of the month. A Corporation that would fall under its own floor once
  the flagged are removed keeps the plain yardstick - losing its members from
  the reading altogether would hide findings, which is the opposite of the
  point. Both readings can be switched back to the plain yardstick on the
  settings page, and the tab says how many characters were left out of it.
- The character page carries a dropdown beside the name with the main's other
  characters, each with the assessment it was given, so a family can be walked
  through without going back to the list every time. It costs nothing: the
  page does not work the grouping out for itself - that would mean a second
  walk over the whole month for the whole alliance, which is exactly the cost
  the tabs were split up to avoid - it takes the grouping the list the reader
  clicked through from was already showing. Opened cold, from the search box
  or a bookmark, there is no grouping to take and no dropdown, and a grouping
  from another month is ignored rather than shown as if it were current. The
  dropdown names which of the four readings the assessments came from, because
  the readings disagree on purpose and a badge without its reading would be a
  verdict from nowhere.
- The two Corporation comparisons list from a threshold now instead of
  ranking everybody. They deliberately had no cut-off - there is no number
  that separates a night shift worker from a script - but the result was that
  five of the ten shown groups were entirely green: the ranking carried the
  information, the colour said "nothing here", and both filled the same table.
  The runs tab already had the answer, so the two follow it: a threshold, and
  the largest values of the month when nobody reaches it, because an empty
  table says the threshold was not met without saying by how much. The
  defaults are argued rather than picked - ten percentage points sits in the
  middle of the gap the journal actually shows between the concentrated
  characters and the flat ones, and four hours is a third of the twelve hour
  scale, which is where the colouring stops calling a distance unremarkable.
- Both readings hand over what they measured as well as what they listed, so
  "not measurable" and "measured and ordinary" stay different answers. The
  footer says which of the two the table is showing.
- The rule the whole first tab rests on is a setting as well: how many entries
  of the same taxed type an hour needs before it counts as active. It decides
  what an active hour is before either of the other two thresholds counts
  anything, and it was the one number on that page nobody could change or even
  see - it appeared only in the sentence above the matrix on a Character page.
- All four bot readings have their thresholds on the settings page, and the
  page is cut into the chapters the app is cut into: one per page of the
  navigation, one sub-chapter per tab, so a knob is looked up where the thing
  it changes is looked at. Eight new settings, and the two run thresholds
  reach the page at all for the first time - they existed on the model and
  were only reachable through the Django admin.
- The thresholds are kept apart per reading even where two of the numbers
  agree today. "Enough payouts to describe a day" and "enough payouts to place
  the middle of a day" are different questions that happen to have the same
  answer at the moment, and one shared field would force whoever tunes one to
  accept the other. The four readings are meant to disagree; shared thresholds
  would tie them back together.
- Each tab prints the settings it was read with. Two already did. A surprising
  list on the other two could not be argued with, because the reader had no
  way to tell a real finding from a threshold somebody had moved.
- The settings page is rendered field by field rather than dumped in one tag,
  which is what allows the grouping - and makes a forgotten field invisible
  rather than broken, since the form still requires it and every save fails
  validation instead. A test walks the form's own field list against the
  rendered page, so the next field cannot be quietly left off.
- Tests for the write path. `update_corp` turns a month of journal entries
  into the row the overview shows, and `corp_has_payed` decides whether that
  row counts as settled - between them the only place the app produces a
  number, and neither had a single test. Twenty cases now cover them: the
  month boundaries as a half open range, the December rollover, which
  `ref_type`s count, which Corporation's entries count, a second run updating
  rather than duplicating, both signs of a payment, the exact-amount rule
  without a Reason code against the at-least rule with one, and the rate
  stored on the row winning over today's configured rate - which is the
  promise that field exists for. Each was checked against a broken copy of the
  code it covers, so none of them can pass for the wrong reason.
- The subtraction that leaves a Character out of their own Corporation's
  baseline is written once instead of three times. All three agreed, which is
  why it was worth collapsing now rather than later: the next change would
  have touched one of them, and nothing would have failed until a chart and
  its own summary line quietly disagreed.
- The Corporation's busy hours are shaded behind the bars rather than painted
  onto them. Colour was carrying two meanings at once - which series a bar
  belongs to, and whether its hour is inside the window - and Chart.js builds
  a legend swatch from the first entry of a colour array, so a Character whose
  first hour fell outside the window got a legend in one colour and most of
  its bars in another. The band also shows what the old version could not: an
  hour where the Character works and the Corporation does not is a bar without
  a band, and the reverse is a band without a bar.
- Each detection has a detail reading of its own, and the Character page shows
  all three beside the matrix it already had - one tab each, fetched when
  opened. The runs reading draws a point per payout with the longest run
  picked out, so an uninterrupted stretch is a vertical line rather than a
  number. The Corporation comparison draws the Character's hours against the
  rest of their Corporation's in shares, since in counts one Character against
  a Corporation is a flat line along the bottom. The clock comparison is drawn
  round a clock face: on a straight axis 23:00 and 01:00 sit at opposite ends
  while being an hour apart.
  All three come from the same functions the lists use, including the baseline
  that leaves the Character out of their own Corporation - a detail page
  disagreeing with the list it was opened from would be worse than none.
- All four bots tabs list one row per main rather than one per Character, and
  say how many of that main's Characters are on the list - one person running
  five accounts is a different finding from five people. A Character Alliance
  Auth does not know forms a group of its own instead of joining an unknown
  bucket, because burying an unregistered Character is the opposite of useful.
  A group of one is printed without a heading; the heading would be noise.
  The main also gets its own column, which is what answers the question for
  the groups that have no heading.
- Characters inside a group are indented under its heading, so a group of
  several is told apart from a row standing on its own at a glance. A group of
  one has no heading and its row stays at the left edge with everything else.
- Only the ten most notable groups are shown, and the footer says how many
  were left out. The lists are ordered by how far out of the ordinary a row
  is, and past the first handful the reader is looking at ordinary people.
- The hour thresholds tab gained the same colour band as the other three,
  measured against the configured days-per-month rather than an absolute.
- `level_for` and `grouped` moved to `db/shared.py`, which is the one module
  the other db modules may import: two of the four areas need them now.
- Times on the new tabs are written the way a clock and a stopwatch write
  them. A time of day was printed as `14.6` and a length as `4.7`; they are
  now `14:39` and `4 h 40 min`, units included. A run shows the span it
  covered as well as how long it lasted, with the date printed once when it
  stayed inside a day and twice when it crossed midnight - which is itself
  worth seeing.
- Two columns in the same table were both headed `Corporation`, once for the
  name and once for the figure being compared against. They now say which is
  which, and every counted figure in the footers uses a plural rule instead
  of reading `1 interruptions allowed`.
- Each row carries how far out of the ordinary it is - green, amber or red,
  always with the word beside the colour. The bands are relative to something
  rather than absolute: a run to the threshold in the settings, a flat day to
  how flat a day can possibly get, a clock offset to the twelve hours that are
  the furthest two times of day can be apart. Reaching the threshold is what
  makes a run strong, so the fallback list - which is made of runs that did
  not reach it - no longer contradicts the sentence printed above it.
- Three more readings of the month on the Bots page, as tabs beside the hour
  thresholds. They disagree with each other by design: a Character at the top
  of one can be absent from the next, and that is the information. Each is
  fetched when its tab is opened rather than computed on every visit.
  *Unbroken runs* counts consecutive payouts. The thresholds aggregate to hour
  buckets and throw the minute away, which is where the evidence is - the game
  pays about every twenty minutes, so an uninterrupted stretch is a chain and
  nothing else is. It is also the only reading that ignores *when* somebody
  plays, which matters for an alliance holding Chinese, American, European and
  Russian groups at once.
  *Against the Corporation* and *Off the Corporation clock* measure a
  Character against their own Corporation rather than against an absolute,
  for the same reason: the alliance's own day is flat across those timezones,
  so a script would look ordinary against it, while a Corporation usually sits
  in one timezone - one in the journal puts 78 percent of its payouts into
  eight hours.
  Both are rankings and carry no threshold, because no number separates a
  night shift from a script; each row shows the Corporation's own figure
  beside the Character's.
- Migration 0013 adds the two settings the run tab needs: how long a run must
  be, and how many interruptions it may contain. The second one exists because
  a daily downtime would otherwise cut every long night into two short ones.
  It counts interruptions rather than naming a time - the journal cannot say
  when the downtime is, since its quietest window is one European Corporation
  asleep. A break past an hour ends a run whatever the allowance says, or one
  allowance would weld a morning and an evening into a twelve hour run.
- Migration 0012 records the longer Match by Reason help text. State only -
  `sqlmigrate` reports it as a no-op, since help_text is not stored in the
  database - so it locks nothing and rewrites no table however large the
  journal behind it is.
- A test that fails when a model change has no migration. The one that got
  through was that help text: it produces no SQL, so nothing broke and
  nothing complained until `migrate` reported "No migrations to apply" and
  warned about unrecorded changes in the same breath.
- Test suite grown to 369 tests.
- The time units in a duration were never extractable. `format_duration`
  called gettext from inside the f-string it was building, which Python runs
  happily - but xgettext reads the source instead of running it and does not
  descend into an interpolation, so `h` and `min` never reached a catalogue
  and would have stayed English in all six languages for good.

### Changed

- The app's JavaScript lives in `eos_tax/static/eos_tax/js/` and is loaded
  with `{% sri_static %}`, the way Alliance Auth loads `timerboard.js` and
  the rest of its own. `statistics.html` was 667 lines, 486 of them a single
  hand written script - more than every other template of the app put
  together, and the app had no `static/` directory at all. It is now 224
  lines, and the four scripts are four files. What that buys beyond length:
  in a template a Django error and a JavaScript error look the same.
- One way for a page to give its script the strings it needs. The view builds
  the dictionary, the page emits a single `json_script`, the file reads it -
  no inline copy to keep in step, and no global. Lazy translations survive
  the trip, so the strings arrive in the reader's language rather than the
  worker's. A test covers both ends of that seam, because renaming either one
  breaks the page in the browser while the response still renders.
- The colour work moved to `eos_tax/db/palette.py`: `_oklab`, `_distance`,
  `_cube_colours` and the rest of the palette maths, 151 lines that had
  nothing to do with tax sums, sitting in the module that computes them.
  `palette.py` deliberately imports no models, so it can be reasoned about on
  its own. `_colour_slots` stays with the statistics: it queries `MonthlyTax`
  and decides which Corporation gets which slot, which is allocation rather
  than colour. `db/statistics.py` is down from 245 lines to 106.
- The bots tests follow the three parts of `db/bots.py` that never call each
  other: detection stays in `test_bots.py`, the character's month moves to
  `test_bot_detail.py`, the name search to `test_bot_search.py`. 878 lines
  become 473, 228 and 125, with the shared fixtures in `factories.py`. The
  set of test names was compared before and after rather than the count.
- `TestPayable` and `TestOpenPaymentCount` moved from `test_views.py` to
  `test_payments.py`. Neither renders a page - one is a calendar rule, the
  other a query - and they only sat there because that file was where the
  payments code used to be tested.
- `db/tax_changes.py` was left alone deliberately. At 406 lines it is the
  largest module, but its twelve functions form one connected call graph:
  there is no seam to cut along, and a split would be a filename rather than
  a boundary. The same measurement is what justified splitting `db_connector`
  earlier, where the four areas called into each other exactly zero times.
- The Match by Reason setting says what it protects against. Without it a
  payment is recognised by its amount and nothing else - not by who sent it,
  not by which month it was for - so two Corporations owing the same sum, or
  one Corporation owing it twice, cannot be told apart and a single transfer
  settles both. That is inherent to matching on an amount; the Reason code
  carries `corporation/month/year`, which is what makes a payment
  identifiable. The help text and the README now say so rather than leaving
  it as a preference.
- Grammar and idiom across the five non-German catalogues. Russian carried
  several outright errors of case and government - `превысить` taking "this
  many days" instead of a number, `изменилась с ... на ...` where the verb
  wants `до`, `в N днях` which means "N days from now" rather than "on N
  days", and a genitive singular after a placeholder. Italian pluralised
  loanwords the same file kept invariable elsewhere and missed three
  elisions. Korean mixed two counting units and rendered "covered" as
  "reflected". Four languages called the busiest day the longest day in one
  place and the busiest in another. Spanish keeps `tasa` for the configured
  rate and `tipo` for the rate recovered from the data: that reads as an
  inconsistency and is not one, and Italian draws the same line with
  `aliquota` and `tasso`.
- Class level fixtures where nothing in the class changes them. Building two
  alliances, two Corporations, their audits, wallet divisions and names ran
  before each of some sixty tests; it now runs once per class. Classes where a
  test writes the configuration keep their per test setup, because objects
  shared across a class are a failure that does not announce itself. The
  suite runs 289 tests in the time 268 used to take, and was checked three
  times in shuffled order to make sure nothing leaks between tests.
- Seven tests were tightened to assertions that can fail. Each was the same
  mistake: `assertContains` takes a substring, and the substring was on the
  page for another reason - `data-order="1"` is the start of `data-order=
  "10.0"` in the next column, `Main` is in Alliance Auth's own menu on every
  page, `value="2"` is the start of the year `2026`, `eostax-zero` is also
  the quick filter button, and both chart names appear in a script block that
  renders whether or not there is a chart. One test claimed to cover the
  migration backfill while creating no row at all; it is renamed to what it
  actually checks, with a note pointing at where the real behaviour is
  covered.
- The fixtures live in `eos_tax/tests/factories.py`. Five test modules used to
  import `create_user` from `test_views`, which made one test module a library
  for the others; `create_tax_row` existed twice with different signatures,
  and building an alliance with a corporation in it was written out six times
  with the same ids declared four times over.
- Four tests that could not fail on their own were removed, and their covering
  tests say so in a docstring. Two more candidates survived the check: one
  asserts a count where the covering test only indexes the first element, and
  one turned out to be weak rather than duplicated and was tightened instead.
- The README gains a note on the manifest trap: Alliance Auth serves static
  files through a manifest, so a template naming a file `collectstatic` has
  not seen yet raises `ValueError` and the page 500s, with a message that
  does not mention the cause.
- The README documents Corp Tax Changes, which shipped without being listed,
  and no longer claims `Character` stays English - none of the seven
  catalogues does that; they translate it in prose and keep the column label
  English. It also gains a Development section: the suite needs a real
  Alliance Auth install, `--keepdb` is the difference between minutes and
  under a minute, and `--parallel 4` roughly halves the rest. More workers are
  not better - on twelve cores eight were slower than four, because the
  database is the bottleneck rather than the CPU.
- The heaviest fixtures write what they are proving rather than several times
  that. A plateau needs three payouts a day, not four; twenty entries in one
  hour show nothing three do not; and a cap is shown by one row past it, not
  five. The cap tests now name the limit instead of repeating the number.
- `db_connector` is now the package `eos_tax/db/`, one module per page:
  `payments`, `statistics`, `bots`, `tax_changes`, plus `shared` for the three
  helpers more than one of them needs. The four areas never called into each
  other, so the file had only grown by addition - every new page appended to
  the same file and every change touched something the other pages import.
  Nothing is re-exported from the package: an importer names the module it
  means, which is what keeps that from coming back. No behaviour changed; the
  definitions were compared against the previous file one by one.

### Removed

- `corp_tax_exists` and `get_alliance_name` are gone. Neither had a caller
  anywhere, not even a test, and `corp_tax_exists` returned the `MonthlyTax`
  class rather than the row its annotation promised. `get_bot_candidates` is
  gone too: its only four callers were tests, so they were exercising a
  wrapper no page takes, and they now go through `get_bot_report` the way the
  view does.

### Fixed

- Opening a Character from any of the four lists dropped the reader onto the
  matrix, whichever list they came from - the same fault the dropdown had, from
  the other direction. The list links keep the open tab now. Two of those links
  are out of reach of the tab event that rewrites them: a list fetched into a
  pane arrives after the event, and the tab that is already open when the page
  loads never fires one at all. Both are handled where they happen.
- The two Corporation comparisons were listing from thresholds that hid most of
  what they measured. Both were set before the yardstick stopped counting
  flagged characters, and that change moved every figure: the gap in the
  journal's own distribution now runs from 11 to 45 points rather than from
  -15 to 25. Ten points and four hours were cutting into the useful range
  rather than under it, so they are zero points and three hours - everything
  at all flatter than the rest of its Corporation, and everything the colouring
  does not already call unremarkable. Fourteen and nine rows where there were
  nine and seven.
- Opening a character page cold - from a bookmark or the search box - left no
  dropdown at all, because the grouping it is built from only exists when the
  reader came from a list. Alliance Auth knows who is on an account without
  touching the journal, so the jump list is always there now; only the
  assessments beside the names are missing, and the heading says so instead of
  naming a reading.
- Jumping to another character through that dropdown dropped the reader back
  onto the matrix. The dropdown exists to compare one reading across a main's
  characters, so that was two clicks per character with the second easy to
  forget. The open tab travels in the url now - which also makes the address
  worth copying and bookmarking - and the way back to the list keeps it too.
  The links are rewritten as the tab changes rather than when one is clicked,
  because a middle click never fires a click handler and a link whose
  behaviour depends on one is a link that lies.
- The Corporation comparison and the clock reading drew a Character against a
  copy of themselves when there was no Corporation left to compare against. A
  Corporation that is one person leaves nothing behind once that person's own
  payouts are taken out, and the fallback handed the Character's own day back
  as the Corporation's - two lines exactly on top of each other, which reads
  as perfect agreement with the Corporation. On the radar chart the two rings
  were literally one ring. The footer did say there was no yardstick, in small
  print, under a picture claiming the opposite. Both readings now send nothing
  for the Corporation, the chart leaves the series out, and the reason is
  stated above the chart rather than below it.
- The first tab's explanation sat above the tab strip on both bot pages, where
  it read as the heading of all four tabs while describing only itself - so
  somebody looking at unbroken runs was being told about hours per day, and
  the three other tabs looked as though nobody had bothered to explain them.
  It sits inside its own tab now, where the other three already had theirs.
- The clock reading took its Corporation middle out of the busy window helper,
  which computes that middle over every hour and ignores its own window
  entirely. It worked, but it made the clock depend on a setting it never
  reads. It asks for the middle directly now, and the two readings share no
  thresholds at all.
- A tick tolerance above the break ceiling is refused. The run walk asks "is
  this still the same tick?" before it asks "is this break short enough to
  forgive?", so a tolerance past the ceiling swallows every gap below itself
  and the ceiling never applies - including to the gaps it exists to end a run
  on.
- The settings tests build their numeric payload from the model instead of
  listing it. Typed out, it broke the moment a threshold was added: every
  settings POST in the suite became an invalid form at once, and an invalid
  form only reports a redirect that did not happen. Six failures, none of them
  about the one missing field.
- A detail page keeps its own section lit in the navigation. `navactive`
  matches the resolved view name, so opening a character or a Corporation
  muted the whole navbar - on the pages where knowing where you are matters
  most, because the way back out of a detail page is a link rather than the
  browser's back button.
- Nobody is measured against a yardstick they helped build. The two tabs that
  compare a Character against their Corporation's day were including that
  Character's own payouts in the Corporation's figure, so somebody
  contributing a third of a Corporation's volume pulled the baseline a third
  of the way towards themselves and hid a third of their own deviation. The
  only ratter in a Corporation was compared against nothing but themselves and
  came out ordinary by construction - which is exactly what a seeded 546
  payout character did until this was fixed. The window is now built from the
  Corporation minus the Character being measured, and a Corporation with
  nothing left over offers no yardstick at all rather than a shadow of one.
- The tooltip on the Corp Tax Changes detail chart said `payouts` and
  `systems` in English while the two columns above it were translated. Both
  strings had been in the catalogues all along as the column headings; the
  chart just never used them.
- `update_corp` no longer dies on a Corporation whose ingame tax rate
  Alliance Auth never learned. `tax_rate` is nullable there - a holding
  imported by hand is the usual case - and formatting it raised `TypeError`.
  The task runs one subtask per Corporation, so that took the subtask down
  while the page went on showing the month as uncalculated. Such a
  Corporation is skipped with a warning instead.
- The overview and the bots list drop their context columns below Bootstrap's
  md. The overview is the only page without `admin_view`, so it is the one
  every member opens on a telephone, and it was the only table in the app with
  no column that gives way - seven of them, two of which are long. Ingame Corp
  Tax and Alliance Tax step aside; which Corporation, how much, for which
  month, the reason to copy and whether it is paid stay. A Corporation at zero
  percent keeps its warning either way, because that marking sits on the
  Corporation cell as well as on the rate. The bots list drops Main and Active
  days, keeping the three figures the call is made on.
- The bot matrix can scroll again. `table-layout: fixed` holds a table inside
  its container whatever it contains, so the `.table-responsive` around it
  never had anything to scroll and eight columns divided up whatever width the
  phone had - about nineteen pixels of text per weekday with the sidebar in.
  The table now has a minimum width for the two to disagree about.
- The rate schedule on the settings page scrolls on its own instead of pushing
  the page sideways. It was the only table in the app without a scroll
  container, and its cells hold form controls, which have a width they will
  not go below.
- The statistics legend no longer gets a scrollbar of its own on a tablet. The
  cap that keeps it level with the chart was written against md while the
  columns break at xl, so between 768 and 1199 pixels the legend already sat
  under the chart at full width and was still capped - the second scrollbar
  the rule set out to avoid.
- The bots runtime line says `slower than usual` in words. It used to turn
  amber and nothing else, which tells a first time reader nothing - they have
  never seen the ordinary colour - and on the light themes that amber reads
  worse than the colour it was standing out from. The colour now only
  underlines the words.
- The quick filters on Corp Tax Changes announce which one is active.
  Bootstrap marks the pressed button with a class, which says nothing to a
  screen reader: all three read alike while the table changed underneath.
- EVE jargon was translated in the prose entries of every catalogue. `bounty`
  had become Kopfgelder, recompensas, primes, taglie, 현상금 and наград - one
  entry each, in all six languages, while the same files wrote `bounty`
  correctly everywhere else. Spanish, Korean and Russian also translated
  `Corporation` and `wallet`, Spanish translated `kills`, and the tooltip on
  the copy button named the field differently from the `Reason` column it sits
  next to, in all six. The rule is now checked against every entry of every
  catalogue rather than two labels on the settings page; each language was
  verified to fail that check when its term is put back. `Character` is
  deliberately left translated in prose - all six do it, and the column label
  stays English.
- Three catalogues dropped `as well as the rate` from the note under the daily
  curve. That clause is the reason the level says little: it carries the rate
  and the system's bounty modifier at once. French, Italian and Russian
  promised the reader an explanation and then gave half of it, with the
  conjunction left dangling. The Korean note on the stored alliance rate said
  last month where the English says past months, which inverts what the stored
  rate is for.
- Corp Tax Changes counted an NPC the static data export does not know as
  worth nothing, which shrank the bounty instead of dropping the payout. A
  Corporation whose kill list held one unpriced rat read as having switched to
  a hundred percent, complete with the marker the quick filter looks for. Such
  a payout is now left out. Nothing in the current journal hits this - every
  NPC of the past year was priced - but a rat from an expansion the export has
  not caught up with is enough.
- A share larger than the whole bounty is no longer read as a rate. It cannot
  be one: the Corporation never receives more than the bounty. It means two
  ratters whose tick, system and kill list happened to match were summed as
  though they were one fleet. Measured over a year of payouts this does not
  currently occur - the fleet groups sit on the same nine percent the single
  payouts do - but the summed value is the one number that can be wrong
  without anything showing it.
- `?year=9999` and `?year=0` returned HTTP 500 on both Corp Tax Changes pages.
  The year was checked for being a number but not for being a year, and the
  range query builds January of the following one, which `datetime` refuses.
  Out of range values fall back to the running year, as a non-numeric one
  already did.
- A blacklisted Corporation no longer appears in Corp Tax Changes or in Bots.
  The overview and the statistics already left it out; these two started from
  the alliance instead and never applied the list, against what the setting
  promises - never taxed and never listed.
- The overview table now groups by what a reader does with it rather than by
  date: the payable month's unpaid rows first, then its paid rows, then the
  not yet payable follow-up month, corporation name breaking every tie inside
  a group. It used to put every paid row - of either month - ahead of every
  unpaid row of the month actually due, burying the one thing a reader opens
  the page to find under rows nobody has to act on yet.
- Two colours that read as barely-there on the Darkly theme are gone. The
  Unbroken Runs chart plotted every payout outside the longest run in
  `--bs-secondary`, which Darkly sets to the same `#444` as the chart's own
  card background - the "other payouts" were there, just not visible. Off the
  Corporation Clock had the same fault the other way round: the Character's
  line used `--bs-primary`, a navy dark enough to all but disappear against
  the chart's grid. Both now draw in `--bs-success`, which reads on both a
  light and a dark canvas.
- The character switcher on a Character page was a `btn-outline-secondary`
  button sitting on its own card header - and Darkly gives both the same
  `#444`, so the button was there but not visible until hovered. It now
  borrows the page's own link colour, which every installed theme already
  picks to read against its card headers, rather than a fixed palette colour
  that happened to collide with one of them.

## [0.2.6] - 2026-09-10

### Added

- Levels read in half points: an ingame rate is set in whole or half percent
  and the measurement lands a hair beside it, so 0.02 shows as 0 and 99.8 as
  100 - which is what makes those two findable, since nobody types 0.02 into a
  search box. Two levels 0.45 points apart can round onto the same half, and
  "9.5 to 9.5" would read as nothing having happened; where that would occur
  the Corporation keeps its exact values.
- The search covers the change column as well as the Corporation name, and two
  buttons filter to the rates worth chasing: a tax switched off and one turned
  all the way up. Typing 0 cannot do that - it also finds 10, 20 and 30 - so
  each row carries a hidden marker in `data-search`, the search counterpart to
  the `data-order` the table already uses for sorting, and the buttons drive
  the same search box rather than a mechanism of their own. Either end of a
  move counts: a Corporation that switched its tax off and one that switched
  it back on both show.
- Test suite grown to 250 tests.

## [0.2.5] - 2026-09-10

### Added

- A move has to reach a minimum to be listed - 0.45 percentage points by
  default, set on the settings page next to the bot thresholds. Below it the
  difference does not change what a Corporation pays by enough to care about.
  The same number decides what counts as one level, so a rate switched once
  jumps clear of it while a rate crept up in several smaller steps would be
  absorbed; toggling is a jump, so that is a trade worth making. A level also
  has to hold for two days, with a three day rolling median before it, which
  is what keeps a single odd day out of the list.
- Settings carries the smallest move that counts as a corp tax change, in
  percentage points, default 0.45. Migration `0011`.

## [0.2.4] - 2026-09-09

### Added

- Every change is its own row, so the table reads as a list of events: a
  Corporation that switched three times appears three times, and sorting by
  name groups its changes together. The detector always found them all - the
  list used to keep one row per Corporation and show only the largest.
- The list is sortable per column and searchable by Corporation, the way the
  overview is. Three columns sort by something other than what they show - the
  move by its size rather than the arrow between two percentages, the date
  chronologically rather than as a written month, the payout count without its
  separators - and the table opens in the order the server sent it, biggest
  move first, instead of DataTables' default of sorting by the first column.
- Test suite grown to 236 tests.

## [0.2.3] - 2026-09-09

### Added

- Test suite grown to 224 tests.

### Changed

- Settings offers only Corporations of the taxed alliances for exclusion.
  Excluding any other one changes nothing, and the full list of everything
  Alliance Auth knows runs long. A Corporation that is already excluded stays
  in the list even after its alliance leaves - dropping it would remove it from
  the form, and the next save would quietly let it back in. The choices follow
  the alliances ticked in the form rather than only the stored ones, so they do
  not lag a save behind.

### Fixed

- The settings form raised `AttributeError` when bound to a plain dict. It
  reached straight for `getlist`, which a request's QueryDict has and a dict
  does not, though both are valid ways to bind a form.

## [0.2.2] - 2026-09-09

### Added

- Corp Tax Changes, a fourth admin page. It lists Corporations whose ingame tax
  rate moved during the year and draws the daily curve behind each of them.
  The corporation wallet only carries the Corporation's own cut - `tax` equals
  `amount` on every bounty row - so the rate is not in it. It is recovered from
  `reason`, which names the NPCs killed, against what the static data export
  says each of them pays: the slice that arrived over the full bounty is the
  rate that was in force at that moment.
  The ratio also carries the system's bounty modifier, so the level on its own
  says little. A step in it does: a Corporation switching its rate moves every
  system on the same day, while the modifier drifts per system, and the number
  of systems behind a step is listed for exactly that reason. Fleet payouts are
  summed back together before measuring - split apart they would report a
  fraction of the rate - and a three day rolling median keeps one noisy day
  from reading as a switch. Without eve_sde the page says so instead of
  breaking.
- Moves are counted in percentage points, so nine percent to ten is one point
  rather than the eleven percent it makes of the old value. That is a
  deliberate trade: only a relative comparison cancels the bounty modifier
  out, so in points the same switch weighs less where the modifier is low.
  Points are what a person means when they say a Corporation went from nine to
  ten. Both levels are shown as percentages - 10.00 % to 2.00 % rather than
  0.1000 to 0.0200 - with the move in points beside them, which is what the
  list sorts by. The columns are named after what the number is: the share of
  the bounty, not the rate. It carries the system's bounty modifier too, and on
  the live data it measures 9.00 % where Alliance Auth records 15 %.
- Overview marks a Corporation whose ingame corp tax is zero. Nothing reaches
  the corporation wallet at that rate, so the row owes nothing and says nothing
  about what the Corporation earned.
- Test suite grown to 216 tests.

### Changed

- The pie is ordered by size, largest slice first, with Other last whatever its
  size. The legend is fed from the same list, so the two agree. The line chart
  keeps its order - there a series is found by its colour, and reshuffling on
  every month change would cost the reader the position they had learned.

## [0.2.1] - 2026-09-09

### Added

- A character on the bots page opens a detail view for the month: a matrix with
  the weekdays as columns and the calendar weeks as rows, holding the active
  hours of each day. The cells are one hue at a share of the busiest day, taken
  from the theme's own primary rather than fixed colours, so it reads on all of
  Alliance Auth's themes. Hovering a day names the hours behind the number.
- A character can be opened straight from the bots page by name. The list only
  ever shows the candidates and the ten longest days, so a character that
  crosses neither was unreachable - and that is exactly who gets looked up when
  someone reports a suspicion. An exact name jumps, a partial one offers what
  it found.
- Each row on the bots page names the Corporation whose tax the character
  contributed to, read from the journal rather than from Alliance Auth - hardly
  any ratter is registered there, so that column would sit as empty as the Main
  one. A character that moved mid month is listed under the Corporation it
  earned most for.
- The menu entry carries a count of the payments that are due - rows that are
  unpaid and already have a reason code to quote. Alliance Auth's own
  `MenuItemHook.count` renders it, the way hrapplications, srp and corptools
  do. Nothing outstanding, no badge.
- Test suite grown to 191 tests.

### Changed

- An hour counts as active once the same taxed journal type appears in it at
  least twice. A single entry used to be enough, which let one stray bounty
  tick stand for an hour of ratting. The rule now lives in one place and the
  bot list, the busiest day column and the detail matrix all use it, so the
  term means one thing. On the live journal for September this leaves 100 of
  335 active hours standing and drops the longest day from 7 hours to 2. The
  thresholds keep their defaults: a bot earns more than two bounties an hour
  and still reaches them, while a player's stray ticks no longer count at
  all.
- Chart colours are midpoints of equal subcubes of the RGB cube, after
  https://stackoverflow.com/a/79300351. Rotating the hue alone never varies
  saturation and lightness, so past the palette's eight slots corporations kept
  drawing the same colour; two different subcubes cannot. Both charts use it,
  so a corporation keeps its colour when the display changes.
  Two departures from the source, both measured with a validator: the cube's
  own grey diagonal and its darkest and lightest corners are skipped, and the
  order is farthest-first instead of by hue. Sorted by hue the worst
  neighbouring pair sits at dE 4.8, which is hard to tell apart even with full
  colour vision; taking the farthest colour each time lifts that to 21.9.
- Statistics reads on a phone. The chart took a desktop height while losing
  two thirds of its width, so below Bootstrap's md it takes viewport height
  instead; the months stay level and every other one is dropped rather than
  rotated; the y axis keeps five ticks instead of eight. The legend drops its
  income column - three columns of grouped digits in 350 pixels wrap into
  something nobody can scan - and no longer caps its height, since it sits
  under the chart there rather than beside it. The key figures move from one
  flex row into two columns.
- Whether a month can be paid is one function now. The overview compared month
  numbers inline and special-cased December, and the menu badge would have had
  to repeat it - two places disagreeing about what is due is worse than no
  badge.

## [0.2.0] - 2026-09-09

### Added

- Settings page. The configuration moved out of `local.py` into the database and
  is edited in the app. Migration `0005` reads the existing `TAX_*` values once
  and carries them over, so an upgrade keeps behaving as before.
- Tax rate schedule. Entries say *from this month on, the rate is X*, open
  ended, so a change can be entered months ahead. The newest entry that is not
  in the future applies.
- Statistics page. Tax per Corporation over a year, either as a trend line or as
  the share of a single month. The legend doubles as a table and its checkboxes
  switch Corporations on and off. Beyond eight Corporations the line style
  carries part of the identity.
- Bots page. Characters whose taxed income looks automated: more than *X*
  different hours of a day, on more than *Y* days of the month, both thresholds
  configurable. Each character is listed with its main. When nothing crosses the
  thresholds the ten longest days of the month are shown instead. A footer
  reports what the evaluation cost, so a slow-down becomes visible before it
  turns into a timeout.
- Statistics: a minimum share in percent, default 2. Corporations below it fold
  into one series or slice. Measured against the live August figures that draws
  twelve of 35 Corporations and still covers 89 percent of the tax. A percentage
  survives changing ISK magnitudes, an absolute amount would not.
- Statistics: a footer with the figures behind the chart - Corporations drawn of
  the total, the share of tax covered, gross PvE income and tax, the last two
  abbreviated to billions with a B.
- Navigation bar with Overview, Statistics, Bots and Settings. The admin pages
  are not offered without `admin_view`.
- Overview shows the applied alliance tax rate as its own column, between the
  ingame corp tax and the amount owed. The rate that produced the amount was
  invisible, so two months at different rates looked like a miscalculation.
  Rows written before the rate was stored per row fall back to the schedule.
- The payment reason on the overview has a copy button. It has to reach the
  ingame transfer character for character, and Clipboard.js is already an
  Alliance Auth bundle. A button rather than the SRP page's icon: the
  `cursor-pointer` class it hangs on is not defined anywhere in Alliance Auth,
  while a button brings the pointer, focus and Enter for free.
- Overview table is sortable per column and searchable by Corporation.
- The alliance tax rate that was applied is stored per `MonthlyTax` row, so a
  later rate change does not rewrite what past months were owed.
- Translations for German, Spanish, French, Italian, Korean and Russian. EVE
  terms stay in English. Only the German catalogue has been reviewed by a native
  speaker.
- Test suite with 139 tests covering access, page content, markup, the
  configuration, bot detection and the translation catalogues, including a check
  that every compiled catalogue matches its source.

### Changed

- The configuration is read where it is used instead of at import time. An edit
  now takes effect without restarting gunicorn and every celery worker.
- Tax rates are entered as percentages instead of fractions. Storage is
  unchanged, the conversion happens in the form.
- Exactly one holding Corporation can be configured; it used to be a list.
  Migration `0008` keeps the entry with the lowest id and reports the rest.
- Statistics and Settings require `admin_view`.
- Overview template rebuilt for Bootstrap 5. It still carried Bootstrap 3 markup
  that no longer had any effect.
- Performance, first pass: the corporation list is fetched in one query instead
  of one per Corporation; journal queries use a half open date range instead of
  `date__year` plus `date__month`, which no index can serve; payment matching
  runs as one query with `exists()` and a date bound instead of two sequential
  full scans; `MonthlyTax` gained an index on the period and a uniqueness
  constraint per Corporation and month; the fallback tax rate is resolved once
  per month instead of once per row. Measured at 1000 characters and 866,000
  journal rows the bot evaluation went from 11.8 s to 4.1 s.
- Statistics formats ISK with dots, the way the overview always has.
  Intl.NumberFormat followed the viewer's locale and printed commas on an
  English browser, so the two pages disagreed about the same figure.
- README rewritten. It documented `local.py` settings that no longer have any
  effect, and its feature sections were empty.

### Fixed

- The `payed` flag was dropped when a monthly row was created for the first
  time, so a freshly recorded month always read as unpaid even when a payment
  had been found.
- `overall_ratted` could be unbound or carry the previous iteration's value in
  `update_corp`.
- Overview sorting never chained. Four `sorted()` calls each worked on the
  original list, so only the last key had any effect.
- Numeric sort values in the overview are no longer localised. A German locale
  rendered the tax rate as `10,0`, which the table then sorted as text.
- The Corporation search on the overview matched nothing. Two overlapping
  DataTables definitions made every column unsearchable.
- Multi line `{# #}` template comments were rendered as visible text. Django
  only treats single line comments that way.
- Tests no longer leak the configuration singleton between cases. django-solo
  caches it in the backend named by `SOLO_CACHE`; a `TestCase` rolls its
  transaction back but not the cache, so a configuration saved in one test
  survived into the next and pointed at a Corporation that no longer existed.
- The DataTables assertion pinned the unhashed file name and broke once the
  static manifest was in place. It checks the versioned path instead.
- The uniqueness constraint moved out of migration `0009` into `0010`, with a
  check in front of it. MariaDB cannot roll DDL back, so adding the index and
  the constraint together left the index behind when the constraint hit
  duplicate rows - the migration was not recorded and the retry then died on
  "Duplicate key name" until someone dropped the index by hand. One schema
  change per migration makes the retry work, and the check names every
  offending Corporation and month instead of letting the database name one.
- Migration `0005` crashed instead of reporting what it could not link. It read
  the field name off a many-to-many manager, which carries no `field`
  attribute, so any alliance or Corporation unknown to Alliance Auth aborted
  the migration - the warning path was the one path never exercised.
- `update_corp` raised `AttributeError` for a Corporation Alliance Auth does not
  know.
- `update_corp` ran once per holding Corporation with identical arguments.
- The percentage in the overview title is rounded instead of truncated. `int()`
  turned 29 percent into 28.

### Removed

- The `TAX_ALLIANCES`, `TAX_CORPORATIONS`, `CORPORATION_BLACKLIST`, `TAX_RATE`,
  `TAX_TYPES`, `USE_REASON`, `LAST_MONTH` and `CURRENT_MONTH` settings are no
  longer read from `local.py`. They are taken over once by migration `0005` and
  can then be deleted from the file.
