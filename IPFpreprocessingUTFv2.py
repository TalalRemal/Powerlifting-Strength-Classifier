import pandas as pd
import os

# 1. Load your dataset
file_name = r"C:\Users\Talal\OneDrive\Desktop\GradProject Folder\ipf_cleanedv5.csv"

if not os.path.exists(file_name):
    raise FileNotFoundError(f"File not found: {file_name}")

df = pd.read_csv(file_name, encoding="utf-8-sig")

# 2. Fix character encoding glitches in the 'Name' column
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

# 3. Clean the 'Age' column: convert to numeric and remove decimals (e.g., 16.5 -> 16)
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Age"] = df["Age"].apply(lambda x: int(x) if pd.notna(x) else x)

# 4. Handle missing values in 'Age'
# Filling missing ages with the median age so models don't crash
median_age = df["Age"].median()
df["Age"] = df["Age"].fillna(median_age)

# 5. Handle missing values in 'AgeClass'
# Filling missing categorical blanks with 'Unknown'
if "AgeClass" in df.columns:
  df["AgeClass"] = df["AgeClass"].fillna("Unknown")

if "BirthYearClass" in df.columns:
  df["BirthYearClass"] = df["BirthYearClass"].fillna("Unknown")
# 6. Save the cleaned dataset back to the CSV file
df.to_csv(file_name, index=False, encoding="utf-8-sig")

print(f"Successfully cleaned and overwritten '{file_name}'!")
print(
    "Names fixed, age decimals rounded, and missing values handled for Age and"
    " AgeClass."
)
print(df[["Name", "Age", "AgeClass", "TotalKg"]].head(10))