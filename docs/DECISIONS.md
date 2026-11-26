# Decisions

The user's decisions on `eos-tax` that hold for good and cannot be seen in
the code, sorted by topic. No session dates: an entry says what holds and
why. When a decision changes, its entry is replaced; superseded entries are
deleted. Not read at session start - look things up with `grep` or by
section.

Unmarked entries are the user's choices; "Claude's call" marks what Claude
decided and the user accepted.

## Permissions

- `basic_access` is held by CEOs and alliance leadership only in
  production, so the scope it opens is meant. The Guest state of `aa_dev`
  holds `admin_view` and `basic_access` on purpose, for testing.
- `basic_access` sees the overview, the menu badge and GM Transactions for
  the **main's Corporation only**, never an alt's - like eos-auth-monitor.
  (First answered "every alt", changed once the scenario was spelled out: an
  alt as a plain member opened a foreign Corporation's amounts and members.)
- A logged-in user without the permission gets 403, not the login page -
  in every eos app alike. Anonymous visitors still go to the login.
- `admin_view` sees the settings page read only; every settings write needs
  `manage_settings`.
- `gm_bots_access` shows the bots and GM Transactions pages with every
  function, both Recalculate buttons and GM notes included, and nothing
  else. Claude's calls: its holders see the progress bar with the bots and
  GM runs only and may dismiss those, not a tax run; the overview redirects
  them to the bots page; no menu badge.
- The Recalculate buttons are offered to whom their endpoints let through:
  `gm_bots_access`, or `admin_view` together with `manage_settings`.
- Corp Tax Changes stays open for any `corp_id`, also outside the taxed
  alliances - `admin_view` may see everything.
- Claude's call: `admin_view` or `gm_bots_access` beside `basic_access`
  still sees everything.

## Tax calculation

- Member wallet entries count only while the character is in the
  Corporation, by corptools' `CorporationHistory`; no history counts
  nothing; a payout the Corporation taxed counts regardless.
- 0% ingame tax is taxed from the member wallets, reconciled with the
  Corporation wallet (key: character, second, system, reason, ref_type;
  fallback within `LOOSE_MATCH_WINDOW`).
- A missing ingame rate is asked from ESI - AA 5.2-5.5 stores 0% as `None`.
  Not written back.
- Former members are not listed as "without wallet audit": ESI
  `/characters/affiliation/` at recalculation, only for characters above
  the threshold, chunks of 1000. ESI down = stays listed.
- The app always works with the previous and the running month; the month
  switches are gone. The task also recalculates unpaid rows three months
  further back; overview and menu badge stay at the two months - an older
  debt is followed up through eos-invoices.
- The blacklist still gets rows from the task. A month with alliance rate 0
  gets no row.
- Claude's call: 2003 is the first month a journal can exist for; earlier
  and future months fall back to the running month.

## Payments

- With reason codes the exact amount first, then the sum; without reason
  codes only the exact amount. One journal side only. Paid rows are looked
  up again for the amount; paid is never taken back.
- Correction payments stay allowed: several transfers with the same code
  add up. Only one transfer naming two codes is refused. No hint on the
  page, the README says it. Claude's calls: a reason naming another `n/n/n`
  beside the code (a date written that way) is refused too; rows settled
  earlier by a two-code transfer stay paid.
- Green when at least one of several payments to a code is exactly the
  amount owed. Claude's calls: both figures turn green; the flag is stored
  on the row; older rows change only on recalculation, no data migration.
- The sum badge's tooltip lists the five highest payments, highest first,
  stored on the row (the overview stays journal-free); beyond five the
  count plus "the 5 largest". Claude's calls: one native `title`, amounts
  joined by " / ", whole ISK; no data migration.

## Overview

- Filter `?show=open|paid|progress|all`, Outstanding the default; sorted by
  Month, then Corporation, nothing else.
- Payment difference badges only for admins and from
  `paid_difference_min_millions` (default 10) on.
- Ages on the bots lists and GM Transactions are stored as days and written
  in the reader's language at render, not the worker's (Claude's call).

## Progress bar and jobs

- Every recalculation shows in the existing bar above every page, step by
  step, however started (button, task, settings change, first visit to a
  month). Admins see it, `gm_bots_access` with the bots and GM runs only.
  Cache only; a finished run offers "Reload", the page does not reload by
  itself.
- Claude's calls: a job already locked is not queued again ("Already being
  calculated."); the bots button recalculates the month the page shows and
  all four lists.
- The GM progress step `characters` stays labelled "Wallet balances and
  ages" although it also works out the alliance membership - left so to
  avoid a string change (Claude's call).

## Bots page

- Five tabs plus "Possibly banned". The four readings (Hours per day,
  Unbroken runs, Against the Corporation, Off the Corporation clock) may
  share logic where it makes sense, but their thresholds are deliberately
  not shared; the disagreement between readings is the point.
- The two Corporation comparisons purge the yardstick: two passes (find the
  bots, rerun without them), not a fixed point. A Corporation that would
  fall under its own floor keeps the plain yardstick; both readings can be
  switched back to it in the settings.
- Every group has a heading, a group of one too. The average day divides by
  active days. `bot_clock_min_concentration` defaults to 12.
- The character page takes its grouping from the list the reader came
  from (session), not computed itself; opened cold it shows the plain alts.
- Copy buttons: Character and Main names. Last login = the character's own
  corptools `last_known_login`, after Age, read at render.
- Red rows by the GM page's rule: a GM transaction in the stored report or
  a wallet below zero now - on every bots list, the audit tab included. The
  bots lists stay red for a cleared character.
- The GM tab of the character page shows the whole account, below-zero rows
  included, notes and cleared tick read only; it ignores the month on
  screen.

## Bots job

- Lists stored in an own table, not the cache; computed by a job that runs
  with the tax job, no own beat entry. A month never computed queues the
  job and the tab says so; the page retries every 20 s (Claude's call).
- A settings save recomputes the previous and the running month at once
  when the fingerprint changed; older months notice on their next visit.
  Claude's calls: the fingerprint covers every `bot_*` field, the taxed
  types, the alliances and the blacklist; a list under another fingerprint
  counts as missing, not shown with a warning; only `listed`, `groups` and
  `stats` are stored.

## Audit tab

- "Listed" means what a tab shows: its first ten mains, or the fallback
  list. Only the listed characters are checked, not the rest of the
  account.
- Current = corptools' `active`; no `CharacterAudit` = "no audit". Read live
  at render (Claude's call), so a renewed token shows at once.
- Characters without an Alliance Auth account are listed as a group of
  their own.
- Groups always by main name; the columns sort inside the groups. Claude's
  calls: own JS (`eosTaxSortGroups`), not DataTables (no RowGroup in AA);
  every main listed, no cap; a character carries the strongest assessment
  of its tabs; not on the character page.

## Possibly banned

- Tab name "Possibly banned", grouped by main. Everything a tab showed
  counts, the fallback list included; all months a character was listed
  in, newest first, as badges linking to that month.
- No known login = left out. Days in the settings, default 30
  (`possibly_banned_min_days`), card at the end of the bots chapter.
- Also characters with a booking with counterparty GM X (not every GM
  counterparty, not a wallet below zero), the character itself, not its
  account; a row ticked "Cleared" still counts. A red "GM" badge in "Listed
  in" links to GM Transactions with `?search="<main>"`.
- Column "Found": the month of the newest GM X booking where there is one,
  else the newest list month (GM before bot, months only). The mains sort by
  their newest character; the table arrives newest first.
- Claude's calls: read live, no job; every stored month whatever its
  fingerprint; ignores the month selector; the field has no `bot_` prefix so
  it stays out of the fingerprint; GM X on either side of the description;
  a plain row column resets "Found"'s icon while the groups stay in date
  order - accepted.

## In-game window button

- On all five bots tabs, beside the listed character only, not on GM
  Transactions or the character page. The chosen character is stored per
  user in the DB (`UiCharacter`), feedback as a status line in the card
  header. Modelled on aa-srp.
- Claude's calls: own ESI client (`providers.py`); the button is always
  clickable, without a choice the server says what to do; any target id is
  accepted (an info window is public).

## GM Transactions

- Own page in the navigation, not a bots tab. Criteria: wallet balance below
  zero now, or a description starting with "GM [" (case-sensitive). Empty
  `context_id` was dropped - it matched market tax, broker fees and the
  like. The whole journal, no month selector, computed by a job.
- The GM job computes the age (as of its run) and stores the "Reason"
  (an old report shows a dash until the next run). Reason sits before
  "Description", searchable, also on the bots GM tab. Claude's calls: both
  hidden on narrow screens; an empty reason is an empty cell.
- Counterparty = the text after the last " and " of the description, not
  corptools' parties. The filter offers only the GM / non-player side, never
  a character. "GM X" by its exact name is red and the only ticked box when
  it occurs; otherwise every box is ticked. Claude's calls: "player" = a
  name with an `EveCharacter`; one box "No counterparty" last; no filter
  with only one counterparty; client-side only.
- "Corporation at the time" is a column of its own, by the tax
  calculation's rule (`_corporation_at`).
- "In the Alliance" as of the GM job's run, for the whole account: a red
  exclamation mark when no character of the account is in, no tick, no
  tooltip naming characters. Two sources, the newer wins: AA's
  `EveCharacter.alliance_id` (`last_updated_affiliations`) against
  corptools' last `CorporationHistory` record. Claude's calls: "the
  alliance" = `tax_alliances`, its Corporations of today; a tie goes to AA;
  left = empty cell, unknown = dash.
- Alliance switch on by default: hides every character whose account has
  no character left in the alliance; a dash (unknown) stays shown. It stays
  on with `?search=`.
- `?search=` (for eos-auth-monitor's link): the main's name only, quoted -
  not the Corporation (hides alts elsewhere), not a hidden column filter.
- Notes: one per row (per booking), 160 characters, popup with Save and
  Cancel, the note as the button's tooltip. Anyone with `admin_view` or
  `gm_bots_access` writes them, not only `manage_settings`. Claude's calls:
  empty saves delete; no edit history, only `updated_by` of the last.
- "Cleared" tick per row needs a note; emptying the note removes the tick.
  A cleared row's alliance mark turns grey, not empty. Switch "Hide cleared
  rows", off by default.
- "Corporations in the Alliance" before "Alliance"; ISK as whole numbers,
  rounded (the user was told and may want truncation).
- Copy button for the Character name; the audit link goes to
  `corptools:reactmain`.

## GM Transactions for CEOs

- The CEO permission is `basic_access`, no new one. Read only: note as
  text, tick as a green check, no popup, no Recalculate.
- "Level 2" (agreed across all eos-* apps): the CEO sees whole accounts -
  every account with a character in the main's Corporation now, a member's
  alt elsewhere and a visitor's main and other alts included, as
  eos-spy-network and eos-auth-monitor show them. Of those accounts every GM
  booking, the data of today and every wallet below zero.
- An account with no character left in the Corporation keeps only the
  bookings made while in it, without wallet, login, Corporation and
  Alliance of today.
- Claude's calls: the CEO's own account counts like any other; Main,
  Corporations in the Alliance and the alliance switch stay for CEOs; the
  footer counts the CEO's rows only; the Character link to corptools stays;
  the bots character page's GM tab stays `BOTS_GM_READ`.

## Translations

- Seven catalogues, the same languages as eos-invoices. Translated by hand
  in the `.po`; EVE jargon English; `ratter` paraphrased everywhere but
  German. `zh_Hans` is machine-translated, terms taken from eos-invoices'
  `tools/glossary.py` (Claude's call).
- Alliance Auth's own translations of the bare column titles Alliance,
  Character and Corporation win on a Chinese (or German) page - accepted. A
  `msgctxt` would fix it in all seven catalogues: offered, not chosen.

## Accepted as they are

Asked and settled; not to be raised again:

- The exception text on the progress bar (it makes a failure easy to find).
- What `basic_access` sees within the main's Corporation, the characters
  without wallet audit included.
- `duration` / `apart_for` on the runs and clock tabs written in the
  worker's language.
- The seeded Ether Element row of 2026-09 stays underpaid: it is the test
  case for an underpayment.
