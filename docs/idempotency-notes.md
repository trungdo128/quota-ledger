# Idempotency Key Notes

- Require a client-provided request ID on every quota debit call.
- Reject duplicate debits within the active billing window.
- Reconcile cached balances against append-only ledger totals.
