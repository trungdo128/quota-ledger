class QuotaLedger:
    def __init__(self) -> None:
        self._balances: dict[str, int] = {}
        self._seen_keys: set[str] = set()

    def credit(self, tenant_id: str, units: int) -> int:
        if units <= 0:
            raise ValueError("units must be positive")
        self._balances[tenant_id] = self._balances.get(tenant_id, 0) + units
        return self._balances[tenant_id]

    def debit(self, tenant_id: str, units: int, request_id: str) -> bool:
        if units <= 0:
            raise ValueError("units must be positive")
        if request_id in self._seen_keys:
            return False
        bal = self._balances.get(tenant_id, 0)
        if bal < units:
            raise RuntimeError("insufficient quota")
        self._balances[tenant_id] = bal - units
        self._seen_keys.add(request_id)
        return True

    def balance(self, tenant_id: str) -> int:
        return self._balances.get(tenant_id, 0)
