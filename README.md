# ASOS Sequential A/B Testing Engine

**Author:** [@ziyanmohammed](https://github.com/ziyanmohammed)
**Dataset:** 78 real online controlled experiments from ASOS (99 treatment arms, anonymized metric names)
**Scale:** 78 experiments · 99 treatment arms · primary, secondary, and guardrail metrics

---

## Executive Summary

An end-to-end A/B testing diagnostic system built on 78 real controlled experiments from ASOS. Because ASOS withheld metric names, the system first infers metric type from statistical fingerprints (binary, count, continuous), then runs SRM detection, significance testing, sequential p-value monitoring, and a peeking-problem analysis to produce a ship/monitor/review decision for every experiment.

**Key findings:**
- Flagged **11 broken experiments** with Sample Ratio Mismatch while ignoring false alarms from multi-million-user samples.
- Quantified the peeking problem on real data: naive daily monitoring declared **58 significant wins**, but only **27 were real** — identifying **31 false positives** caused by early stopping.
- Shipped an interactive **Streamlit dashboard** surfacing SRM status, metric effects, sequential p-value trajectories, and a recommendation per experiment.

---

## Results at a glance

| Check | Finding |
|:---|:---|
| **Experiments processed** | 78 experiments · 99 treatment arms |
| **Metric inference** | Classified anonymized metrics by statistical fingerprint: binary / count / continuous |
| **SRM detection** | Combined statistical + practical significance gates; flagged **11 broken experiments** without multi-million-user false alarms |
| **Peeking analysis** | Naive daily monitoring: **58 wins declared** → only **27 real** → **31 false positives** from early stopping |
| **Deliverable** | Interactive Streamlit dashboard with SRM status, metric effects, sequential p-value trajectory, and ship/monitor/review decision |

---

## Dataset & Metric Inference

- **Source:** 78 online controlled experiments from ASOS, spanning 99 treatment arms.
- **Challenge:** Metric names were intentionally withheld, so the system could not assume which columns were conversions, revenue, or counts.
- **Approach:** Built a **metric inference layer** that inspects each metric’s statistical fingerprint:
  - **Binary:** values restricted to `{0, 1}` (e.g., conversion, click)
  - **Count:** non-negative integers with count-like dispersion (e.g., sessions, orders)
  - **Continuous:** real-valued distributions (e.g., spend, revenue)
- Inferred metric types determine which statistical tests, variance formulas, and guards are applied.

---

## Repository structure

asos-sequential-ab-testing-engine/
├── app.py / streamlit_app.py # Interactive Streamlit dashboard
├── notebooks/ # Exploration & analysis notebooks (if used)
├── src/ or scripts/ # Metric inference, SRM, sequential tests, peeking analysis
├── results/ # Per-experiment results / CSV outputs
├── data/ # Sample or processed data (see notes below)
├── requirements.txt # Python dependencies
├── .gitignore
└── README.md # This file


*(Adjust folder/file names to match your actual files.)*

---

## How to reproduce

### 1. Requirements
- Python 3.10+
- Packages: `pandas`, `numpy`, `scipy`, `scikit-learn`, `streamlit`, `plotly`, `matplotlib`, `seaborn`

```bash
pip install -r requirements.txt

2. Run the Streamlit dashboard
bash
streamlit run app.py
Then open the local URL shown in the terminal (usually http://localhost:8501).

3. Re-run the analysis pipeline
Run the analysis script/notebook (adjust name as needed):

bash
python analysis.py
Outputs (SRM flags, significance results, peeking comparison, decision table) are written to results/.

Skills demonstrated
Experimentation — SRM detection with statistical and practical significance gates, primary/secondary/guardrail metric handling, sequential p-value monitoring, peeking-problem quantification, ship/monitor/review decision framework.

Statistics — statistical fingerprinting for unknown metric types (binary, count, continuous), hypothesis testing, variance-based inference, multiple-metric experiment evaluation.

Python & Engineering — pandas, NumPy, scipy, scikit-learn; modular analysis pipeline across 78 experiments / 99 treatment arms; interactive Streamlit dashboard; reproducible structure.

Product analytics judgment — turning 78 experiment outputs into clear decisions while explicitly diagnosing the false-positive cost of early stopping (31 false wins vs 27 real).

Honest caveats
Metric names were withheld in the ASOS dataset, so metric type classification relies on statistical properties rather than explicit labels.

The sequential/peeking analysis is performed on the observed experiment data; where day-by-day timestamps are unavailable, cumulative monitoring is analyzed across observed sample checkpoints.

ASOS raw data is shared for analysis purposes — check dataset redistribution terms before republishing full raw files; processed outputs and code are included for reproducibility.

License
Analysis and code: MIT. Dataset: ASOS (reproduced for research/portfolio purposes).

