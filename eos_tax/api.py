"""Read API for other apps; a stable contract, change it only together with its users.

eos-auth-monitor marks the accounts with a GM transaction against "GM X". It
imports this module inside an ``apps.is_installed("eos_tax")`` guard and
checks the permissions itself - ``eos_tax.admin_view`` or
``eos_tax.gm_bots_access`` for everything, ``eos_tax.basic_access`` for the
main's Corporation through ``corporation_id``; nothing here checks one.

Everything comes from the GM job's stored report, as on GM Transactions: no
journal is read.

- ``gm_x_character_ids(*, corporation_id=None) -> set[int]``: the EVE
  character IDs GM Transactions lists with the counterparty "GM X"; with
  ``corporation_id`` only those that Corporation's CEO sees there. Empty
  before the job's first run.
"""

from eos_tax.db import gm_transactions

__all__ = ["gm_x_character_ids"]


def gm_x_character_ids(*, corporation_id: int | None = None) -> set[int]:
    return gm_transactions.gm_x_character_ids(corporation_id)
