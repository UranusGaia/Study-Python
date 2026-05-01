import json
import csv
import io
from dataclasses import dataclass, asdict
from pathlib import Path
import tempfile

# --- json ---
data = {
    "name": "Alice",
    "age": 30,
    "scores": [95, 87, 92],
    "address": {"city": "Berlin", "zip": "10115"},
    "active": True,
    "notes": None,
}

# Serialize
s = json.dumps(data, indent=2)
print(s[:80])

# Compact
compact = json.dumps(data, separators=(",", ":"))
print(compact[:60])

# Deserialize
obj = json.loads(s)
print(obj["address"]["city"])

# Custom encoder for non-serializable types
from datetime import date

class DateEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, date):
            return obj.isoformat()
        return super().default(obj)

event = {"title": "Meeting", "date": date(2024, 3, 15)}
print(json.dumps(event, cls=DateEncoder))

# Custom decoder
def decode_date(obj: dict) -> dict:
    if "date" in obj:
        obj["date"] = date.fromisoformat(obj["date"])
    return obj

decoded = json.loads('{"title": "Meeting", "date": "2024-03-15"}', object_hook=decode_date)
print(decoded["date"], type(decoded["date"]))

# File I/O
with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
    json.dump(data, f, indent=2)
    path = f.name

with open(path) as f:
    loaded = json.load(f)
print(loaded["name"])
Path(path).unlink()


# --- csv ---
rows = [
    ["name", "department", "salary"],
    ["Alice", "Engineering", "90000"],
    ["Bob", "Marketing", "70000"],
    ["Carol", "Engineering", "85000"],
]

# Write to string buffer
buf = io.StringIO()
writer = csv.writer(buf, quoting=csv.QUOTE_MINIMAL)
writer.writerows(rows)
print(buf.getvalue())

# Read back
buf.seek(0)
reader = csv.reader(buf)
for row in reader:
    print(row)

# DictWriter / DictReader
records = [
    {"name": "Alice", "dept": "Eng", "salary": 90000},
    {"name": "Bob",   "dept": "Mkt", "salary": 70000},
]

buf2 = io.StringIO()
writer2 = csv.DictWriter(buf2, fieldnames=["name", "dept", "salary"])
writer2.writeheader()
writer2.writerows(records)

buf2.seek(0)
for row in csv.DictReader(buf2):
    print(row["name"], row["salary"])
