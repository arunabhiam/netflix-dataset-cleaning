import numpy as np
import pandas as pd


df = pd.read_csv("netflix_titles.csv")

# 1. Drop duplicates
df = df.drop_duplicates()

# 2. Clean placeholder values like 'NA', 'N/A', 'Unknown'
df = df.replace(["NA", "N/A", "na", "n/a", "unknown", "Unknown", ""], np.nan)

# 3. Drop rows missing critical info
critical_cols = ['title', 'director', 'cast', 'country', 'duration', 'date_added', 'rating']
df = df.dropna(subset=critical_cols)

# 4. Convert date_added to datetime
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# 5. Extract year and month
df['year_added'] = df['date_added'].dt.year
df['month_added'] = df['date_added'].dt.month

# 6. Clean rating
df['rating'] = df['rating'].str.strip()

# 7. Clean duration
df['duration_int'] = df['duration'].str.extract(r'(\d+)').astype(float)
df['duration_type'] = df['duration'].str.extract(r'([a-zA-Z]+)').astype(str)

# Normalize duration_type
df['duration_type'] = df['duration_type'].str.lower().map({
    'min': 'Minutes',
    'season': 'Seasons',
    'seasons': 'Seasons',
}).fillna("Unknown")

# 8. Split multiple values
df['country'] = df['country'].str.split(', ')
df['listed_in'] = df['listed_in'].str.split(', ')

# 9. Standardize text cols
for col in ['title', 'director', 'cast']:
    df[col] = df[col].astype(str).str.strip()

# 10. Create cleaned description
df['description_clean'] = df['description'].astype(str).str.strip().str.lower()
df = df.drop(columns=['description','duration'])

# Exploded version
df_exploded = df.explode('country').explode('listed_in')

df.to_csv("netflix_cleaned.csv", index=False)
df_exploded.to_csv("netflix_cleaned_exploded.csv", index=False)

print("Files saved as netflix_cleaned.csv and netflix_cleaned_exploded.csv")
