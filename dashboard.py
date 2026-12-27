import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# ---------- 1. Page config ----------
st.set_page_config(
    page_title="Experimentation Readout",
    layout="wide",
)

# ---------- 2. Cached data loader ----------
@st.cache_data
def load_data():
    effects    = pd.read_parquet("effects_with_roles.parquet")
    decisions  = pd.read_parquet("experiment_decisions.parquet")
    seq        = pd.read_parquet("sequential_summary.parquet")
    timeseries = pd.read_parquet("primary_metric_timeseries.parquet")
    return effects, decisions, seq, timeseries

effects, decisions, seq, timeseries = load_data()

# ---------- 3. Sidebar ----------
st.sidebar.header("Experiment selector")

all_experiments = sorted(decisions["experiment_id"].unique())
selected_exp = st.sidebar.selectbox("Experiment ID", all_experiments)

variants_in_exp = sorted(
    decisions[decisions["experiment_id"] == selected_exp]["variant_id"].unique()
)
selected_variant = st.sidebar.selectbox("Variant ID", variants_in_exp)

# ---------- 4. Pull this experiment × variant's rows ----------
decision_row = decisions[
    (decisions["experiment_id"] == selected_exp) &
    (decisions["variant_id"] == selected_variant)
].iloc[0]

effect_rows = effects[
    (effects["experiment_id"] == selected_exp) &
    (effects["variant_id"] == selected_variant)
]

# ---------- 5. Header ----------
st.title("Experimentation Readout Dashboard")
st.subheader(f"Experiment `{selected_exp}` — Variant `{selected_variant}`")

# ---------- 6. Decision banner ----------
if decision_row["decision"] == "SHIP":
    st.success(f"✅ **SHIP** — {decision_row['reason']}")
elif decision_row["decision"] == "MONITOR":
    st.warning(f"⏸️ **MONITOR** — {decision_row['reason']}")
else:
    st.error(f"🔍 **REVIEW** — {decision_row['reason']}")

# ---------- 7. Metric cards ----------
st.markdown("### Metric results")
cols = st.columns(4)
for i, (_, row) in enumerate(effect_rows.sort_values("metric_id").iterrows()):
    with cols[i]:
        st.metric(
            label=row["metric_label"],
            value=f"{row['lift_rel']*100:+.3f}%",
            delta=f"p = {row['p_value']:.4f}",
        )

# ---------- 8. Sequential chart ----------
st.markdown("### Sequential p-value over time")

series = timeseries[
    (timeseries["experiment_id"] == selected_exp) &
    (timeseries["variant_id"] == selected_variant)
].sort_values("time_since_start")

if len(series) > 0:
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=series["time_since_start"],
        y=series["p_value"],
        mode="lines",
        name="p-value",
        line=dict(color="blue", width=2),
    ))
    fig.add_hline(y=0.05,  line_dash="dash", line_color="red",   annotation_text="naive 0.05")
    fig.add_hline(y=0.005, line_dash="dash", line_color="green", annotation_text="corrected 0.005")
    fig.update_layout(
        xaxis_title="Days since experiment start",
        yaxis_title="p-value",
        yaxis_type="log",
        height=420,
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("No time-series data available for this variant.")

# ---------- 9. Raw decision table ----------
st.markdown("### Raw decision record")
st.dataframe(
    decision_row.to_frame().T,
    use_container_width=True,
)