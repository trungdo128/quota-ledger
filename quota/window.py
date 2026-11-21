from datetime import datetime, timezone


def month_window(ts_utc: datetime | None = None) -> str:
    dt = ts_utc or datetime.now(timezone.utc)
    return dt.strftime("%Y-%m")
