# Handover

Where the work on `eos-tax` stands, for the next session. Describes a
moment; where it contradicts the code, the code is right. At most 300 lines:
`/push` rewrites it and never appends.

Elsewhere: lasting rules and traps in `CLAUDE.md`, the history in
`CHANGELOG.md`, the user's lasting decisions in `docs/DECISIONS.md` - read
that one only when a task touches it (`grep -n <topic> docs/DECISIONS.md` or
one section), not at session start.

## State

- Version: `0.4.30`, 2026-11-19 (GM Transactions shows a CEO whole
  accounts).
- Not deployed yet: none - the user updates the eos apps in production
  directly (2026-11-26).
- Working tree: `docs/AUDIT.md` is deleted on purpose (the user,
  2026-11-26), not committed yet. Its findings TAX-01 to TAX-09 are all
  implemented (0.4.21, see `CHANGELOG.md`); the decisions are in
  `docs/DECISIONS.md`.
- 875 tests (860 without the `translations` tag), green at the 0.4.30
  commit. All seven catalogues complete.
- What the app does today: it calculates each Corporation's monthly PvE tax
  for the configured alliances from the wallet journals corptools collects,
  checks the payments against reason codes and shows what is outstanding.
  On top it hunts bots (four readings of a month's payouts, an audit tab,
  "Possibly banned") and lists GM transactions and wallets below zero.

## Pages

| Page | Permission | What |
|---|---|---|
| Overview | `basic_access` (main's Corporation; all with `admin_view` too); `gm_bots_access` alone is redirected to Bots | Monthly rows of the previous and the running month, payment state |
| Settings | `admin_view` read only, `manage_settings` writes | Rates, thresholds per bots reading, Recalculate per Corporation |
| Statistics | `admin_view` | Chart of income and tax per year and alliance |
| Corp Tax Changes | `admin_view` | Ingame tax changes per Corporation |
| Bots | `admin_view`, `gm_bots_access` | Five tabs plus "Possibly banned", Recalculate, in-game window button |
| Bots character page | as Bots | One character's account, detail tabs, GM tab |
| GM Transactions | `admin_view`, `gm_bots_access`; `basic_access` read only for the main's Corporation's accounts | GM bookings and wallets below zero, notes, Cleared |

Bots tabs:

| Tab | What it shows |
|---|---|
| Hours per day | different hours of a day, on enough days |
| Unbroken runs | a chain of payouts at the game's twenty minute tick |
| Against the Corporation | share of income inside the Corporation's busy hours |
| Off the Corporation clock | distance between the two middles of the day |
| Without current audit | characters on the four lists without a current corptools audit |
| Possibly banned | listed (or GM X) characters whose last login is past `possibly_banned_min_days` |

The page reads, the jobs compute: `bots`, `bot_signal` and GM Transactions
render stored lists (`BotReport`, `GmReport`) for the current fingerprint,
else queue the job and show the pending note. The readings are listed in
`bot_store.READINGS`; the character page still computes live. Both jobs run
with `run_update_alliance`; the lists are as fresh as its last run
("computed … EVE").

## Open

- **eos-auth-monitor still builds the whole GM page**: its
  `sources.gm_transactions.character_ids()` calls `get_gm_page` on every
  page view. eos-tax now offers `eos_tax.api.gm_x_character_ids(*,
  corporation_id=None)` (unreleased, 2026-11-26); eos-auth-monitor is
  switching to it in its own session. Release eos-tax first: an older
  eos-tax in production has no `eos_tax.api`.
- Known limit: the stored bots lists take names, mains and ages when the job
  runs. A character moved to another main shows under the old one until
  the next run of that month; past months are recomputed only after a
  fingerprint change. The audit tab regroups live.
- Known limit of the counterparty filter: a character Alliance Auth does not
  know, named second and not the wallet owner, still shows as a box; so does
  the tail of a player name with " and " in it standing second (`_parties`
  splits at the last " and ").
- Known limit: rows written before migrations 0023/0024 show no characters
  and no calculation time until recalculated; rows paid before 0025 never
  get a "recorded as paid" time.

## Dev instance

- Migrations 0001-0037 applied to `aa_dev`.
- The Guest state holds `admin_view` and `basic_access` on purpose; nobody
  holds `gm_bots_access` or `manage_settings` (checked 2026-11-26).
- `eos_tax_botreport`: 16 rows (2026-05, -06, -09, -10) - our own table,
  safe to overwrite or delete. Nobody listed has a corptools audit, so the
  audit tab lists everyone as "no audit"; "Possibly banned" is empty (no
  listed character has a login).
- `eos_tax_gmreport`: one report of 2026-11-25. The dev data has no GM
  booking and no negative balance, so GM rows can only be seen in tests.
- `eos_tax_gmnote` and `eos_tax_uicharacter` are empty.
- Both month switches were on before 0035 dropped them
  (`~/aa-dev/eos-tax-month-flags-before-0035.json`).
- Old test databases lie around in MySQL (`test_aa_dev_5` to `_8`, `_a1`,
  `_fix`, `_lang`, `_pay`, `test_main_session_4`); dropping them needs the
  user's yes.

## Seeded test data

Five characters under the main **Kaskade Prime** (user `kaskade`), all in
Ether Element (98633815), 636 journal rows in September 2026:

| Character | Shows up on |
|---|---|
| Kaskade Beta | Hours per day, Against the Corporation, Off the clock |
| Kaskade Alpha | Unbroken runs |
| Kaskade Delta | Against the Corporation, Off the clock |
| Kaskade Gamma | Against the Corporation, Off the clock |
| Kaskade Prime | nothing - it is the main |

Beta holds 546 of Ether Element's 1249 payouts and covers 21 of 24 hours -
the character the purged yardstick was found on.

The seed also counts as tax: Ether Element's September 2026 row owes
1,497,770,014 instead of 1,200,970,014, and the real payment of exactly the
latter leaves it unpaid with -296,800,000 - kept on purpose as the
underpayment test case.

Removal and rollback records, next to the dev instance:

| | |
|---|---|
| `~/aa-dev/seeded-bot-family.json` | every id the seed created - its `entries` are journal `entry_id`s, not primary keys |
| `~/aa-dev/seeded-beta-move-undo.json` | Beta's Corporation before the move |
| `~/aa-dev/seeded-cleanup-record.json` | the audit and division removed on 14.09. |

Address these rows by their explicit ids, never by a filter - see
`CLAUDE.md`.
