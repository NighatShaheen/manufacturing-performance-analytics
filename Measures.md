# Power BI measures

Create each expression separately using **New measure**. The measures respond to the machine, shift and date filters.

## Production volume

```dax
Total Production = SUM(Manufacturing_Shifts[UnitsProduced])
```

## Defective units

```dax
Total Defective Units = SUM(Manufacturing_Shifts[DefectiveUnits])
```

## Defect rate

```dax
Defect Rate = DIVIDE([Total Defective Units], [Total Production], 0)
```

The fallback of zero applies when production is zero or blank. Every shift in the sample has production. For real data, consider omitting the fallback to distinguish missing production from a defect-free shift.

## Downtime in hours

```dax
Total Downtime Hours = DIVIDE(SUM(Manufacturing_Shifts[DowntimeMinutes]), 60)
```

## Machine availability

```dax
Machine Availability =
DIVIDE(
    SUM(Manufacturing_Shifts[ScheduledMinutes]) - SUM(Manufacturing_Shifts[DowntimeMinutes]),
    SUM(Manufacturing_Shifts[ScheduledMinutes])
)
```

Format both counts as whole numbers with thousands separators. Show downtime with two decimal places. Format defect rate and availability as percentages with two decimal places. Set card display units to None.
