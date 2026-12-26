import pandas as pd
import os
# 1. Load your dataset
input_file = r"C:\Users\Talal\OneDrive\Desktop\GradProject Folder\ipf_cleanedv5.csv"

output_file = "ipf_with_history.csv"
df = pd.read_csv(input_file, encoding="utf-8-sig")

print(f"Loaded '{input_file}' successfully. Processing historical features...")

# 2. Parse dates correctly and sort chronologically by athlete and date
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df = df.sort_values(by=["Name", "Date"]).reset_index(drop=True)

# 3. Compute historical Prior Best metrics (expanding max shifted by 1 row)
# Prevents data leakage by only looking at past competitions
lifts = {
    "Best3SquatKg": "Prior_Best_Squat",
    "Best3BenchKg": "Prior_Best_Bench",
    "Best3DeadliftKg": "Prior_Best_Deadlift",
    "TotalKg": "Prior_Best_Total",
}

for lift_col, prior_col_name in lifts.items():
  df[prior_col_name] = (
      df.groupby("Name")[lift_col]
      .expanding()
      .max()
      .shift(1)
      .reset_index(level=0, drop=True)
  )
  # Fill NaN for a lifter's very first competition with 0
  df[prior_col_name] = df[prior_col_name].fillna(0)

# 4. Add the Career Meet Counter feature (strictly sequential per athlete)
df["Career_Meet_Count"] = df.groupby("Name").cumcount() + 1

# 5. Save the fully processed dataset to a new CSV file with utf-8-sig encoding
df.to_csv(output_file, index=False, encoding="utf-8-sig")

print(f"\nFeature engineering complete! Saved output to '{output_file}'.")
print("\n--- Preview of Processed Data ---")
print(
    df[[
        "Name",
        "Date",
        "TotalKg",
        "Prior_Best_Total",
        "Career_Meet_Count",
    ]].head(10)
)