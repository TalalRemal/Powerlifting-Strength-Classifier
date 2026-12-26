import pandas as pd

# Update this path to where your openpowerlifting.csv file is located
file_path = r'C:\Users\Talal\OneDrive\Desktop\GradProject Folder\openipf-2026-10-24\openipfproject.csv'

df = pd.read_csv(file_path, low_memory=False)
print(df.head())
# 2. Filter for full powerlifting meets (Squat, Bench, Deadlift)
df_clean = df[df['Event'] == 'SBD'].copy()

# 3. Drop columns with excessive missing values or unnecessary granular fields
cols_to_drop = ['State', 'MeetState', 'MeetTown']
df_clean.drop(
    columns=[col for col in cols_to_drop if col in df_clean.columns],
    inplace=True,
)

# 4. Drop completely empty columns (100% NaN) and any accidental index columns
df_clean = df_clean.dropna(axis=1, how='all')
df_clean = df_clean.loc[:, ~df_clean.columns.str.contains('^Unnamed')]

# 5. Drop individual sparse attempt columns (keeping Best3 final lift columns)
attempt_cols = [
    col
    for col in df_clean.columns
    if any(
        x in col
        for x in [
            'Squat1',
            'Squat2',
            'Squat3',
            'Squat4',
            'Bench1',
            'Bench2',
            'Bench3',
            'Bench4',
            'Deadlift1',
            'Deadlift2',
            'Deadlift3',
            'Deadlift4',
        ]
    )
]
df_clean.drop(
    columns=[c for c in attempt_cols if c in df_clean.columns], inplace=True
)

# 6. Drop rows missing fundamental target and body metrics
critical_cols = [
    'TotalKg',
    'BodyweightKg',
    'Sex',
    'Best3SquatKg',
    'Best3BenchKg',
    'Best3DeadliftKg',
]
df_clean.dropna(
    subset=[col for col in critical_cols if col in df_clean.columns],
    inplace=True,
)

# 7. Clean and convert numeric columns
numeric_cols = [
    'Age',
    'BodyweightKg',
    'Best3SquatKg',
    'Best3BenchKg',
    'Best3DeadliftKg',
    'TotalKg',
    'Dots',
    'Wilks',
]
for col in numeric_cols:
  if col in df_clean.columns:
    df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')

df_clean.dropna(subset=['TotalKg', 'BodyweightKg'], inplace=True)

# 8. Remove disqualified athletes ('DQ')
if 'Place' in df_clean.columns:
  df_clean = df_clean[df_clean['Place'].astype(str).str.upper() != 'DQ']

# Remove the '+' sign from all text/object columns (like WeightClassKg, Division, etc.)
for col in df_clean.select_dtypes(include=['object']).columns:
  df_clean[col] = df_clean[col].str.replace('+', '', regex=False)

# If WeightClassKg became a string because of the '+', convert it back to numeric safely
if 'WeightClassKg' in df_clean.columns:
  df_clean['WeightClassKg'] = pd.to_numeric(
      df_clean['WeightClassKg'], errors='coerce'
  )

# 9. Extract Year and filter for meets from 2015 onwards
df_clean['Year'] = pd.to_datetime(df_clean['Date'], errors='coerce').dt.year
df_clean = df_clean[df_clean['Year'] >= 2015].copy()

print(f'Cleaned and filtered shape (2015+): {df_clean.shape}')

# 10. Save as CSV
df_clean.to_csv('ipf_cleanedv4.csv', index=False)
print('Successfully saved cleaned dataset as ipf_cleanedv4.csv!')