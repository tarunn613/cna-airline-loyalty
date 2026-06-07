# CNA Airline Loyalty — Churn Analysis & Retention Strategy

A comprehensive data science project that predicts member churn risk, segments customers, and generates personalized retention recommendations with ROI calculations for an airline loyalty program.

---

## Overview

This project builds an end-to-end customer retention system for an airline loyalty program covering **16,738 members**. It combines predictive modeling, explainability, survival analysis, and personalized next-best-action recommendations — all consolidated into a single Power BI-ready dataset.

**Key outputs:**
- Churn probability scores for every member (4-model stacking ensemble, ~96% accuracy)
- 5-tier risk classification with intervention priorities
- RFM-based customer segmentation
- SHAP-driven explanations of why each member is at risk
- 6-month, 12-month, and 24-month survival probabilities
- CLV forward projections and revenue-at-risk estimates
- Personalized next-best-action (NBA) recommendations with ROI
- Power BI dashboard with 90+ visualizations

---

## Project Structure

```
cna-airline-loyalty/
├── config.py                           # Central input/output path config (resolves paths relative to the repo)
├── requirements.txt                    # Python dependencies (pip install -r requirements.txt)
├── Phase1_Data_Cleaning.ipynb          # Data loading, cleaning, feature engineering (31 features)
├── Phase2_EDA.ipynb                    # Exploratory data analysis (50+ charts)
├── Phase3_Churn_Model.ipynb            # Model training: LR, Random Forest, XGBoost, Stacking
├── Phase4b_Prediction_Analysis.ipynb   # Risk tier classification & member profiling
├── Phase5_Segmentation.ipynb           # RFM scoring + K-means customer segmentation
├── Phase6_Advancements.ipynb           # SHAP explainability, CLV projection, retention ROI
├── Phase6b_SurvivalAnalysis.ipynb      # Kaplan-Meier curves & Cox proportional hazards
├── Phase7_NBA_Framework.ipynb          # Next Best Action personalization engine
├── powerbi_masterfile_generator.py     # Consolidates all outputs into one Power BI dataset
├── data/
│   ├── raw/                            # Source CSV files
│   └── processed/                      # All model outputs, CSVs, and chart images
└── dashboard/
    ├── powerbi_dashboard.pbix          # Power BI dashboard file
    └── Theme.json                      # CNA brand color theme
```

---

## Data Sources

Three raw CSV files located in `data/raw/`:

| File | Rows | Description |
|------|------|-------------|
| `Customer Loyalty History.csv` | 16,737 | One row per customer — demographics, card tier, CLV, enrollment/cancellation dates |
| `Customer Flight Activity.csv` | 392,936 | Monthly flight activity — flights, distance (km), points accumulated/redeemed |
| `Calendar.csv` | 2,557 | Date dimension table for Power BI hierarchy |
| `Airline Loyalty Data Dictionary.csv` | — | Field definitions and metadata |

**Key relationship:** Loyalty Number links the two transactional tables (1 customer → many monthly records).

---

## Pipeline Phases

### Phase 1 — Data Cleaning & Feature Engineering
- Merges flight activity into the customer master record
- Handles missing values, encoding, and UTC date parsing
- Engineers **31 features** across recency, frequency, monetary, trend, consistency, and lifecycle dimensions
- **Outputs:** `master_loyalty_data.csv`, `flight_activity_clean.csv`

### Phase 2 — Exploratory Data Analysis
- Churn distribution, demographic breakdowns, CLV analysis
- Flight behavior, points economy, enrollment cohort patterns
- **Outputs:** 50+ PNG charts in `data/processed/images/`

### Phase 3 — Churn Prediction Models
Four models trained on the 31 engineered features (80/20 stratified split, 5-fold CV):

| Model | CV ROC-AUC | CV F1 |
|-------|-----------|-------|
| Logistic Regression | 0.9750 ± 0.0042 | 0.8425 ± 0.0065 |
| Random Forest | 0.9779 ± 0.0036 | 0.8813 ± 0.0068 |
| XGBoost | — | — |
| **Stacking Ensemble** | **Primary model** | **~96% accuracy** |

Class imbalance (12% churn rate) addressed via `class_weight='balanced'` across all models.

- **Output:** `master_with_predictions.csv` — all 4 churn probability scores per member

### Phase 4b — Risk Classification & Member Profiling
Active members classified into 5 risk tiers based on the stacking ensemble score:

| Tier | Threshold | Members | % |
|------|-----------|---------|---|
| Safe | p < 0.8% | 11,394 | 77.7% |
| Low | 0.8% ≤ p < 1.5% | 1,812 | 12.4% |
| Moderate | 1.5% ≤ p < 5.0% | 958 | 6.5% |
| High | 5.0% ≤ p < 20% | 396 | 2.7% |
| Critical | p ≥ 20% | 110 | 0.7% |

- **Output:** `active_members_risk_classified.csv`

### Phase 5 — Customer Segmentation
- RFM (Recency, Frequency, Monetary) scoring
- K-means clustering with elbow method and silhouette analysis
- Identifies segments: Loyal Core, Rising Stars, Price Conscious, Dormant/At-Risk, Lapsed
- **Output:** `master_segmented.csv`

### Phase 6 — Advanced Analytics
Three analytical layers built on top of the base predictions:

1. **SHAP Explainability** — Per-member top churn driver, feature attribution beeswarm and waterfall charts
2. **CLV Forward Projection** — 12-month expected lifetime value, vitality score, CLV trajectory classification
3. **Retention ROI Calculator** — Intervention cost vs. revenue recovery per member; outputs ranked priority list

- **Output:** `master_phase6.csv`, `retention_priority_list.csv` (1,269 high-value at-risk members)

### Phase 6b — Survival Analysis
- **Kaplan-Meier estimator** — Survival curves by risk tier, segment, and card tier
- **Cox Proportional Hazards** — Hazard ratios quantifying how each feature accelerates or slows churn
- Per-member predictions for 6m, 12m, 24m survival probability and expected churn month
- **Output:** `survival_predictions.csv`

### Phase 7 — Next Best Action (NBA) Framework
Four-step per-member recommendation engine:
1. **Eligibility** — Filter applicable actions by member attributes
2. **Propensity** — Score likelihood of response per segment/action pair
3. **Value** — Calculate expected net revenue after intervention cost
4. **Selection** — Pick action maximising `propensity × net_value`

Actions range from standard newsletter (safe members) to priority outreach, card upgrades, points bonuses, and win-back campaigns.

- **Output:** `nba_recommendations.csv` (16,738 rows × 16 columns)

---

## Consolidated Output

`powerbi_masterfile_generator.py` merges all 7 phase outputs into one denormalized table:

| File | Rows | Columns | Purpose |
|------|------|---------|---------|
| `powerbi_master_final.csv` | 16,738 | 65+ | Single source of truth for Power BI |

This file includes: churn probabilities, risk tiers, RFM segments, SHAP top drivers, CLV projections, survival odds, ROI metrics, and NBA recommendations — one row per member.

---

## Key Metrics Delivered

| Question | Output Column(s) |
|----------|-----------------|
| Who is at risk? | `stacking_churn_prob`, `risk_tier` |
| Why are they at risk? | `shap_top_driver`, `shap_top_value` |
| When will they churn? | `surv_6m`, `surv_12m`, `surv_24m`, `expected_churn_month` |
| What's the priority? | `retention_priority_rank`, `net_roi` |
| What should we do? | `nba_action`, `nba_description` |
| What's the ROI? | `nba_cost`, `revenue_recovery`, `net_roi` |

---

## Power BI Dashboard

The `.pbix` file connects to `powerbi_master_final.csv` and uses the CNA brand theme:

| Color | Hex | Usage |
|-------|-----|-------|
| Dark Navy | `#1A3C6E` | Primary background, headers |
| Teal | `#2E86AB` | Charts, active states |
| Gold | `#F6AE2D` | Highlights, KPIs |
| Red | `#E63946` | Churn/risk indicators |
| Green | `#2DC653` | Safe/healthy indicators |

**Dashboard sections:** Churn Overview, Risk Distribution, Segmentation, Survival Analysis, Revenue at Risk, NBA Actions, Demographics, Points Economy, Geographic Breakdown.

---

## Tech Stack

| Category | Libraries / Tools |
|----------|------------------|
| Language | Python 3 |
| Notebooks | Jupyter |
| Data manipulation | pandas, numpy |
| Machine learning | scikit-learn, xgboost |
| Survival analysis | lifelines |
| Explainability | shap |
| Visualization | matplotlib, seaborn, plotly |
| BI / Reporting | Microsoft Power BI |
| Documents | Microsoft Word (.docx) |

---

## Requirements

- **Python 3.9+**
- All dependencies are listed in [`requirements.txt`](requirements.txt). Install everything with:

  ```bash
  pip install -r requirements.txt
  ```

**Key libraries:** pandas & numpy (data handling), scikit-learn & XGBoost (modelling), lifelines (survival analysis), SHAP (model explainability), matplotlib & seaborn (visualisation), and Jupyter (to run the notebooks).

---

## Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd cna-airline-loyalty
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Place raw data files** in `data/raw/`:
   - `Customer Loyalty History.csv`
   - `Customer Flight Activity.csv`
   - `Calendar.csv`
   - `Airline Loyalty Data Dictionary.csv`

4. **(Optional) Configure input/output paths** — every path lives in `config.py` and resolves relative to the project folder, so the notebooks run as-is after cloning. To use custom locations, set environment variables before launching Jupyter (`CNA_RAW_DIR`, `CNA_PROCESSED_DIR`, `CNA_IMG_DIR`).

5. **Run notebooks in order** — start Jupyter from the project root so `import config` resolves:
   ```
   Phase1 → Phase2 → Phase3 → Phase4b → Phase5 → Phase6 → Phase6b → Phase7
   ```

6. **Generate the consolidated Power BI dataset:**
   ```bash
   python powerbi_masterfile_generator.py
   ```

7. **Open `dashboard/powerbi_dashboard.pbix`** in Power BI Desktop and refresh the data source to point to `data/processed/powerbi_master_final.csv`.

---

## Output Files Reference

| File | Location | Description |
|------|----------|-------------|
| `master_loyalty_data.csv` | `data/processed/` | Cleaned base dataset (50 cols) |
| `master_with_predictions.csv` | `data/processed/` | + 4 churn probabilities (54 cols) |
| `master_segmented.csv` | `data/processed/` | + RFM segments and K-means clusters |
| `master_phase6.csv` | `data/processed/` | + SHAP, CLV projection, ROI (67 cols) |
| `survival_predictions.csv` | `data/processed/` | Kaplan-Meier & Cox survival outputs |
| `nba_recommendations.csv` | `data/processed/` | Personalized action per member |
| `retention_priority_list.csv` | `data/processed/` | 1,269 high-value at-risk members ranked by ROI |
| `active_members_risk_classified.csv` | `data/processed/` | 14,670 active members with risk tiers |
| `flight_activity_clean.csv` | `data/processed/` | Time-series activity for dashboarding |
| `powerbi_master_final.csv` | `data/processed/` | Full consolidated dataset (65+ cols) |

---

## Business Context

The airline loyalty program has a **12% historical churn rate** (2,068 cancelled out of 16,738 members). The system identifies the **1,269 highest-priority members** for retention intervention, ranked by expected net ROI. Personalized actions are recommended per member based on their risk tier, RFM segment, SHAP-identified churn drivers, and survival timeline.
