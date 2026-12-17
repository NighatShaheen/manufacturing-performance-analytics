"""Recalculate the Q1 2026 Power BI metrics using only the Python standard library."""
import csv
from pathlib import Path

with Path(__file__).with_name("Manufacturing_Shifts.csv").open(newline="") as stream:
    rows = list(csv.DictReader(stream))

assert len(rows) == len({(r["Date"], r["Machine"], r["Shift"]) for r in rows}) == 720
for r in rows:
    for field in ("UnitsProduced", "DefectiveUnits", "ScheduledMinutes", "DowntimeMinutes"):
        r[field] = int(r[field])
    assert 0 <= r["DefectiveUnits"] <= r["UnitsProduced"]
    assert 0 <= r["DowntimeMinutes"] <= r["ScheduledMinutes"]

def metrics(group):
    units, defects, down, scheduled = (
        sum(row[key] for row in group)
        for key in ("UnitsProduced", "DefectiveUnits", "DowntimeMinutes", "ScheduledMinutes")
    )
    return f"{units:,} units | {defects:,} defects | {defects/units:.2%} defective | {down/60:.2f} h down | {1-down/scheduled:.2%} available"

print("Factory", metrics(rows))
for machine in sorted({r["Machine"] for r in rows}):
    subset = [r for r in rows if r["Machine"] == machine]
    print(machine, metrics(subset))
    for shift in ("Day", "Evening"):
        print(" ", shift, metrics([r for r in subset if r["Shift"] == shift]))

def downtime(group):
    return sum(r["DowntimeMinutes"] for r in group)

c = [r for r in rows if r["Machine"] == "Machine C"]
faults = [r for r in c if r["MainStopReason"] == "Sensor fault"]
print(f"Machine C share of factory downtime: {downtime(c)/downtime(rows):.1%}")
print(f"Machine C sensor-fault shifts: {len(faults)}, {downtime(faults)/60:.2f} h, {downtime(faults)/downtime(c):.1%} of C downtime")
print("Shifts affected:", sorted({r["Shift"] for r in faults}))
