import pandas as pd
import numpy as np

import nbformat
import nbconvert
from nbconvert.preprocessors import ExecutePreprocessor
import os, sys, time

# ── CONFIG ────────────────────────────────────────────────────────────────────
import config  # paths come from config.py - see CONFIG_SETUP.md
INPUT_FOLDER  = config.OUT_PATH_CSV   # processed folder (reads prior phase outputs)
OUTPUT_FOLDER = config.OUT_PATH_CSV   # processed folder (writes the final master)
# ─────────────────────────────────────────────────────────────────────────────

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

print("Loading phase outputs...")

master   = pd.read_csv(os.path.join(INPUT_FOLDER, "master_phase6.csv"))
survival = pd.read_csv(os.path.join(INPUT_FOLDER, "survival_predictions.csv"))
nba      = pd.read_csv(os.path.join(INPUT_FOLDER, "nba_recommendations.csv"))

print(f"  master_phase6       : {master.shape}")
print(f"  survival_predictions: {survival.shape}")
print(f"  nba_recommendations : {nba.shape}")

# Merge survival
merged = master.merge(
    survival[["Loyalty Number","surv_6m","surv_12m","surv_24m",
              "expected_churn_month","churn_within_12m","churn_within_24m"]],
    on="Loyalty Number", how="left"
)

# Merge NBA — rename actual column names to expected output names
merged = merged.merge(
    nba[["Loyalty Number","nba_action","nba_description",
         "nba_cost","nba_propensity","nba_score"]].rename(columns={
        "nba_action":      "best_action",
        "nba_description": "action_desc",
        "nba_cost":        "action_cost",
        "nba_propensity":  "action_rec_rate",
    }),
    on="Loyalty Number", how="left"
)

# Fill defaults for churned/dormant members not in NBA output
merged["best_action"]     = merged["best_action"].fillna("Do Nothing")
if "action_code" not in merged.columns:
    merged["action_code"] = pd.NA
merged["action_code"]     = merged["action_code"].fillna("A0")
merged["action_desc"]     = merged["action_desc"].fillna("Standard newsletter")
merged["action_cost"]     = merged["action_cost"].fillna(0)
merged["action_rec_rate"] = merged["action_rec_rate"].fillna(0)
merged["nba_score"]       = merged["nba_score"].fillna(0)

# Round for cleaner Power BI display
float_4dp = ["churn_prob_stack","churn_prob_lr","churn_prob_rf","churn_prob_xgb",
             "dormancy_rate","recent_activity_ratio","vitality_score",
             "surv_6m","surv_12m","surv_24m"]
for c in float_4dp:
    if c in merged.columns:
        merged[c] = merged[c].round(4)

money_2dp = ["CLV","forward_clv","revenue_at_risk","intv_cost",
             "revenue_recovered","net_roi","nba_score"]
for c in money_2dp:
    if c in merged.columns:
        merged[c] = merged[c].round(2)

out_path = os.path.join(OUTPUT_FOLDER, "powerbi_master_final.csv")
merged.to_csv(out_path, index=False, encoding="utf-8-sig")

size = os.path.getsize(out_path) / 1e6
print(f"\n[OK] powerbi_master_final.csv saved")
print(f"   {merged.shape[0]:,} rows  x  {merged.shape[1]} columns  ({size:.1f} MB)")
print(f"   Location: {out_path}")
