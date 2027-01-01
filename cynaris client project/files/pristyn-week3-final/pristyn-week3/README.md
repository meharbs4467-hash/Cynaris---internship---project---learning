# Patient Funnel Pipeline – Week 3

## Project Overview
This project builds a repeatable Python data pipeline to analyse healthcare appointment data, calculate baseline metrics, and perform basic data quality checks.

## Data Sources
Three CSV datasets are used:
- Healthcare appointments (2025)
- Sunrise Hospital patient satisfaction (2023–24)
- Sunrise Hospital resource utilisation (2023–24)

Note: The satisfaction and resource utilisation datasets are used only for contextual metrics. They are not linked to the 2025 appointment records and should not be interpreted as Pristyn Care operational results.

## Funnel Analysis
The appointment funnel uses these stages:

1. Appointment booked
2. Appointment attended (no_show = 0)
3. Consultation recorded (consultation_mins > 0)

Baseline funnel results:
- Booked: 2,000
- Attended: 1,676
- Drop-off from booked to attended: 16.2%
- Consultation recorded: 1,676
- Drop-off from attended to consultation recorded: 0%

These results are calculated from the supplied appointment dataset.

## Baseline Metrics
The pipeline calculates:
- No-show rate
- Average waiting time
- Average patient satisfaction
- Recommendation percentage
- Bed occupancy
- Surgery completion rate

## Data Quality Checks
The pipeline checks resource utilisation values and consistency between appointment attendance and consultation records.

## How to Run

Install dependencies:

    pip install -r requirements.txt

Run the pipeline:

    python pipeline.py

## Output Files
Results are saved in the outputs folder:
- baseline_metrics.csv
- data_quality_checks.csv
- funnel_metrics.csv
- no_show_by_segment.csv
- funnel.png

## Version Control
The project uses Git to track changes to the analysis scripts and documentation.
