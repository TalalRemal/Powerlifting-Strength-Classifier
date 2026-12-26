# CSV to Parquet Conversion Script
# To be able to upload it in Github. The Csv went from 130MB to 21MB.
# Kind Regards, Talal

import pandas as pd
import os

# Read CSV using UTF-8 encoding
df = pd.read_csv(
    "openpowerlifting_improved.csv",
    encoding="utf-8"
)

# Convert to Parquet
df.to_parquet(
    "openpowerlifting_improved.parquet",
    engine="pyarrow",
    compression="snappy",
    index=False
)

# Check file size
size = os.path.getsize(
    "openpowerlifting_improved.parquet"
) / (1024**2)

print(f"Rows: {len(df):,}")
print(f"Columns: {len(df.columns)}")
print(f"Parquet size: {size:.2f} MB")

print("Conversion completed successfully!")