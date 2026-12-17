# Manufacturing performance dashboard
## Dashboard Preview

![Manufacturing Performance Dashboard](dashboard.PNG)

**Nighat Shaheen · Power BI · DAX · Q1 2026**

Which machine should maintenance inspect first, and where should the quality team investigate defects? The two teams have different priorities. Machine C lost the most time, while Machine B had the highest defect rate despite having the best availability.

## Quarterly results

The simulated factory produced **606,072 units** across four machines. Of those, **12,974** were defective. All machines had the same scheduled hours, making their downtime totals directly comparable.

| Machine | Units produced | Defective units | Defect rate | Downtime (hours) | Availability |
|---|---:|---:|---:|---:|---:|
| A | 152,371 | 2,613 | 1.71% | 58.90 | 95.91% |
| B | 153,679 | 4,975 | **3.24%** | 57.43 | 96.01% |
| C | 147,287 | 2,607 | 1.77% | **103.63** | 92.80% |
| D | 152,735 | 2,779 | 1.82% | 58.70 | 95.92% |
| **Factory** | **606,072** | **12,974** | **2.14%** | **278.67** | **95.16%** |

## Where to investigate

- **Maintenance — Machine C.** It accounted for 37.2% of factory downtime. All 38 of its shifts that listed sensor fault as the main stop reason were evening shifts. They accounted for 56.10 hours, or 54.1% of its downtime. Review evening maintenance logs and sensor alerts first.
- **Quality — Machine B.** The day and evening defect rates were 3.22% and 3.26%. Both exceeded the factory rate. Check calibration and material batches across both shifts before drawing conclusions about operators.

Each record lists just one main stop reason for the entire shift. Event-level logs would be needed to establish how many minutes each individual fault caused.

## Explore the report

1. Start with all machines, both shifts and the full quarter selected. The five cards should match the factory row above.
2. Select Machine C in the downtime chart. Compare the highlighted portions of the stop-reason bars. Use the Shift slicer to compare day and evening results.
3. Clear that selection and select Machine B. Compare its two bars in the defect-rate chart. The written Q1 insights describe the full quarter and stay fixed when the filters change.

## Reproduce the analysis

[Manufacturing_Shifts.csv](Manufacturing_Shifts.csv) contains simulated data for 90 days × 4 machines × 2 shifts, giving 720 unique records. Each row represents one machine on one date and shift. The data were generated for this portfolio exercise.

Import the CSV into Power BI Desktop as `Manufacturing_Shifts`. Set Date to Date, the four quantity and minute fields to Whole number, and the remaining fields to Text. Create the five measures in [Measures.md](Measures.md) separately. To check the results independently, run `python verify.py` from this folder with Python 3.8 or later. No external packages are required.

| Chart | Category | Measure | Legend |
|---|---|---|---|
| Machine downtime | Machine | Total Downtime Hours | — |
| Downtime by stop reason | MainStopReason | Total Downtime Hours | — |
| Defect rate by machine | Machine | Defect Rate | — |
| Defect rate by shift | Machine | Defect Rate | Shift |

Use Machine and Shift dropdowns and a Date range slicer. Calculate the overall defect rate from total defects divided by total production so larger shifts carry the correct weight.
