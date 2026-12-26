import pandas as pd
import os
file_path = r"C:\Users\Talal\OneDrive\Desktop\GradProject Folder\openpowerlifting_with_specialization.csv"

# Let's test reading the raw file directly with Korean encodings and print the first few rows of the Name column
for enc in ['cp949', 'euc-kr']:
    try:
        df = pd.read_csv(file_path, encoding=enc, low_memory=False)
        print(f"--- Successfully read with {enc} ---")
        # Print a sample of names to see if they look like real Korean text now
        name_col = [col for col in df.columns if 'name' in col.lower()]
        if name_col:
            print(df[name_col[0]].dropna().head(10))
            
            # If this works, save it immediately!
            output_path = rf"C:\Users\Talal\OneDrive\Desktop\GradProject Folder\openpowerlifting_korean_{enc}_fixed.csv"
            df.to_csv(output_path, index=False, encoding='utf-8-sig')
            print(f"Saved fixed file to: {output_path}\n")
            break
    except Exception as e:
        print(f"Failed with {enc}: {e}")