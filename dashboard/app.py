from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Ontario ED Wait Analytics", layout="wide")
st.title("Ontario Emergency Department Wait Analytics")

data_dir = Path("data/processed")
reports_dir = Path("reports")

if not (data_dir / "hospital_waits.csv").exists():
    st.warning("Run `make data && make analyze` before opening the dashboard.")
    st.stop()

hospital = pd.read_csv(data_dir / "hospital_waits.csv")
kpis = pd.read_csv(reports_dir / "kpis.csv") if (reports_dir / "kpis.csv").exists() else pd.DataFrame()
hospital_only = hospital[hospital["hospital_name"].str.lower() != "ontario"].copy()

if not kpis.empty:
    kpi_map = dict(zip(kpis["metric"], kpis["value"], strict=False))
    cols = st.columns(4)
    cols[0].metric("Provincial avg", f"{kpi_map['provincial_average_hours']:.1f} hrs")
    cols[1].metric("Median hospital", f"{kpi_map['median_hospital_average_hours']:.1f} hrs")
    cols[2].metric("P90 hospital", f"{kpi_map['p90_hospital_average_hours']:.1f} hrs")
    cols[3].metric("Hospitals reported", f"{kpi_map['reported_hospital_count']:.0f}")

st.subheader("Hospital Waits")
st.dataframe(hospital_only.sort_values("average_hours", ascending=False), use_container_width=True)

figure_path = reports_dir / "figures" / "hospital_wait_distribution.png"
if figure_path.exists():
    st.image(str(figure_path))
