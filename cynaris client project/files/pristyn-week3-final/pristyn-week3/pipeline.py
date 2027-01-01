"""Run: python pipeline.py  (reads the three CSVs in data/)"""
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

a = pd.read_csv("data/da_healthcare_appointments.csv",
                parse_dates=["booking_date", "appointment_date"]).drop_duplicates("appointment_id")
s = pd.read_csv("data/sunrise_patient_satisfaction.csv").drop_duplicates("survey_id")
r = pd.read_csv("data/sunrise_resource_utilisation.csv").drop_duplicates("record_id")

attended = a.no_show == 0
consulted = attended & (a.consultation_mins > 0)
stages = ["Appointment booked", "Attended", "Consultation recorded"]
n = [len(a), int(attended.sum()), int(consulted.sum())]
f = pd.DataFrame({"stage": stages, "appointments": n})
f["drop_off_%"] = ((1 - f.appointments / f.appointments.shift()) * 100).round(1)
f["from_booked_%"] = (f.appointments / n[0] * 100).round(1)
f.to_csv("outputs/funnel_metrics.csv", index=False)

lead = (a.appointment_date - a.booking_date).dt.days
a["lead_time"] = pd.cut(lead, [-1, 2, 7, 14, 999], labels=["0-2 days", "3-7", "8-14", "15+"])
seg = []
for c in ["specialty", "department", "insurance_type", "patient_age_group", "reason", "lead_time"]:
    g = a.groupby(c, observed=True).no_show.agg(appointments="size", no_show_rate="mean").reset_index()
    g.columns = ["value", "appointments", "no_show_%"]
    g["no_show_%"] = (g["no_show_%"] * 100).round(1)
    g.insert(0, "segment", c)
    seg.append(g)
pd.concat(seg).to_csv("outputs/no_show_by_segment.csv", index=False)

base = {
    "no_show_rate_%": a.no_show.mean() * 100,
    "avg_wait_mins_appointments": a.wait_time_mins.mean(),
    "avg_satisfaction_out_of_5": s.overall_satisfaction.mean(),
    "would_recommend_yes_%": (s.would_recommend == "Yes").mean() * 100,
    "bed_occupancy_%": r.occupied_beds.sum() / r.total_beds.sum() * 100,
    "surgery_completion_%": r.surgeries_completed.sum() / r.surgeries_scheduled.sum() * 100,
}
pd.Series(base).round(1).to_csv("outputs/baseline_metrics.csv", header=["value"], index_label="metric")
checks = {
    "rows_occupied_beds_over_total": int((r.occupied_beds > r.total_beds).sum()),
    "rows_icu_occupied_over_total": int((r.icu_beds_occupied > r.icu_beds_total).sum()),
    "rows_surgeries_completed_over_scheduled": int((r.surgeries_completed > r.surgeries_scheduled).sum()),
    "attended_with_zero_consultation": int((attended & (a.consultation_mins == 0)).sum()),
    "no_show_with_consultation_time": int((~attended & (a.consultation_mins > 0)).sum()),
}
pd.Series(checks).to_csv("outputs/data_quality_checks.csv", header=["rows"], index_label="check")

fig, ax = plt.subplots(figsize=(10, 3.8))
for i, row in f.iterrows():
    ax.barh(i, row.appointments, left=(n[0] - row.appointments) / 2, color="#2a6f97")
    note = f"{row.appointments:,}" + ("" if i == 0 else f"  |  drop-off {row['drop_off_%']}%")
    ax.text(n[0] * 1.02, i, note, va="center")
ax.set_yticks(range(3), stages); ax.invert_yaxis(); ax.set_xticks([]); ax.set_xlim(0, n[0] * 1.4)
ax.spines[["top", "right", "bottom"]].set_visible(False)
ax.set_title("Appointment funnel")
plt.tight_layout(); plt.savefig("outputs/funnel.png", dpi=160)

print(f.to_string(index=False)); print(pd.Series(base).round(1)); print(checks)
print(pd.concat(seg).to_string(index=False))
