import unittest
from datetime import datetime, timezone
from quota.ledger import QuotaLedger
from quota.window import month_window


class TestQuota(unittest.TestCase):
    def test_idempotent_debit(self):
        q = QuotaLedger()
        q.credit("org1", 100)
        self.assertTrue(q.debit("org1", 30, "req-1"))
        self.assertFalse(q.debit("org1", 30, "req-1"))
        self.assertEqual(q.balance("org1"), 70)

    def test_window_format(self):
        dt = datetime(2026, 12, 2, tzinfo=timezone.utc)
        self.assertEqual(month_window(dt), "2026-12")


if __name__ == "__main__":
    unittest.main()
