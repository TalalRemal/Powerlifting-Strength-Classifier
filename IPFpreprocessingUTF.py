import os
import pandas as pd

# 1. Load your existing CSV (using utf-8-sig to fix the character encoding issues)
file_name = r"C:\Users\Talal\OneDrive\Desktop\GradProject Folder\ipf_cleanedv5.csv"

if not os.path.exists(file_name):
    raise FileNotFoundError(f"File not found: {file_name}")

df = pd.read_csv(file_name, encoding="utf-8-sig")

# 2. Fix character encoding glitches in the 'Name' column if any remain
df["Name"] = (
    df["Name"]
    .astype(str)
    .apply(
        lambda x: x.encode("latin1", errors="ignore")
        .decode("utf-8", errors="ignore")
        if any(char in x for char in ["Ã", "Å"])
        else x
    )
)

# 3. Ensure the 'Date' column is datetime format and sort chronologically
df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values(by=["Name", "Date"]).reset_index(drop=True)

# 4. Compute the exact historical Prior Best metrics requested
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

# 5. Add the Career Meet Counter feature
df["Career_Meet_Count"] = df.groupby("Name").cumcount() + 1

# 6. Overwrite the *same* CSV file with the cleaned names and new features
df.to_csv(file_name, index=False, encoding="utf-8-sig")

print(f"Successfully updated and overwritten '{file_name}'!")
print(
    df[[
        "Name",
        "Date",
        "TotalKg",
        "Prior_Best_Total",
        "Career_Meet_Count",
    ]].head(10)
)