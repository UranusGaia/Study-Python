from datetime import datetime, date, time, timedelta, timezone, UTC
import zoneinfo   # Python 3.9+

# --- date ---
today = date.today()
print(today, today.year, today.month, today.day)
print(today.weekday(), today.strftime("%A"))   # 0=Mon

# --- datetime ---
now = datetime.now()
utc_now = datetime.now(UTC)
print(now.isoformat())
print(utc_now.isoformat())

# Construction
dt = datetime(2024, 3, 15, 12, 30, 0)
print(dt.strftime("%d %B %Y %H:%M"))

# Parse
parsed = datetime.fromisoformat("2024-03-15T12:30:00")
print(parsed)

parsed2 = datetime.strptime("15/03/2024 14:00", "%d/%m/%Y %H:%M")
print(parsed2)

# --- timedelta arithmetic ---
one_week  = timedelta(weeks=1)
two_hours = timedelta(hours=2)

print(today + one_week)
print(now + two_hours)
print((date(2025, 1, 1) - today).days, "days until 2025")

# Total seconds
td = timedelta(days=1, hours=6, minutes=30)
print(td.total_seconds())

# --- timezone-aware datetimes ---
utc    = timezone.utc
berlin = zoneinfo.ZoneInfo("Europe/Berlin")
tokyo  = zoneinfo.ZoneInfo("Asia/Tokyo")

moment = datetime(2024, 6, 15, 12, 0, tzinfo=utc)
print(moment.astimezone(berlin))
print(moment.astimezone(tokyo))

# Naive vs aware
naive  = datetime(2024, 1, 1)
aware  = datetime(2024, 1, 1, tzinfo=utc)
print(naive.tzinfo)    # None
print(aware.tzinfo)    # UTC

# --- common patterns ---
# Start of day
def start_of_day(dt: datetime) -> datetime:
    return dt.replace(hour=0, minute=0, second=0, microsecond=0)

# Days between
def business_days(start: date, end: date) -> int:
    count = 0
    cur = start
    while cur < end:
        if cur.weekday() < 5:   # Mon-Fri
            count += 1
        cur += timedelta(days=1)
    return count

print(business_days(date(2024, 1, 1), date(2024, 1, 15)))

# Timestamp conversion
import time as time_mod
ts = time_mod.time()
print(datetime.fromtimestamp(ts, tz=utc))
print(datetime.now(UTC).timestamp())
