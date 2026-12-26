import pandas as pd
import numpy as np
import os
# --- 1. LOAD YOUR DATASET RIGHT AT THE TOP ---
# Replace 'cleaned_ipf_dataset.csv' with your actual CSV file name
file_path = r"C:\Users\Talal\OneDrive\Desktop\GradProject Folder\ipf_cleanedv5.csv" 

print(f"Reading file: {file_path}...")
df = pd.read_csv(file_path)


# --- 2. DEFINE THE METADATA PROFILER FUNCTION ---
def profile_dataset(df: pd.DataFrame) -> dict:
    """
    Extracts structural, quality, and statistical metadata from a Pandas DataFrame.
    """
    
    # Total number of rows in the dataset
    total_rows = len(df)
    
    # Total number of columns (features) in the dataset
    total_cols = len(df.columns)
    
    # Calculate the total RAM memory footprint in Megabytes (MB)
    memory_mb = df.memory_usage(deep=True).sum() / (1024 * 1024)
    
    # Count completely duplicate rows
    duplicates = df.duplicated().sum()
    
    column_metadata = []
    
    for col in df.columns:
        s = df[col] # Select the current column
        
        dtype = str(s.dtype)
        nulls = s.isnull().sum()
        null_pct = (nulls / total_rows) * 100 if total_rows > 0 else 0
        unique_vals = s.nunique(dropna=True)
        sample_vals = s.dropna().unique()[:3].tolist()
        
        col_meta = {
            "column_name": col,
            "data_type": dtype,
            "non_null_count": total_rows - nulls,
            "null_count": nulls,
            "null_percentage": round(null_pct, 2),
            "unique_values": unique_vals,
            "sample_values": sample_vals
        }
        
        # Add descriptive statistics for numeric columns
        if np.issubdtype(s.dtype, np.number):
            col_meta["mean"] = round(float(s.mean()), 2) if not s.isnull().all() else None
            col_meta["std"] = round(float(s.std()), 2) if not s.isnull().all() else None
            col_meta["min"] = s.min() if not s.isnull().all() else None
            col_meta["max"] = s.max() if not s.isnull().all() else None
        else:
            col_meta["mean"] = col_meta["std"] = col_meta["min"] = col_meta["max"] = None
            
        column_metadata.append(col_meta)
        
    return {
        "dataset_summary": {
            "total_rows": total_rows,
            "total_cols": total_cols,
            "memory_usage_mb": round(memory_mb, 3),
            "duplicate_rows": duplicates,
            "duplicate_percentage": round((duplicates / total_rows) * 100, 2) if total_rows > 0 else 0
        },
        "columns": pd.DataFrame(column_metadata)
    }


# --- 3. RUN THE PROFILER AND DISPLAY RESULTS ---
metadata = profile_dataset(df)

# Print overall dataset summary
print("\n--- DATASET SUMMARY ---")
for key, value in metadata["dataset_summary"].items():
    print(f"{key}: {value}")
    
# Print column-level metadata table
print("\n--- COLUMN METADATA PROFILE ---")
print(metadata["columns"].to_string())

# Optional: Export to CSV for your presentation
# metadata["columns"].to_csv("ipf_metadata_report.csv", index=False)