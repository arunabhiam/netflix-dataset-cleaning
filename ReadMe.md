# Netflix Movies & TV Shows Dataset Cleaning

This document explains the cleaning process applied to the **Netflix Movies and TV Shows dataset** from Kaggle.  
The goal was to make the dataset more consistent, structured, and analysis-ready.

---

##  Steps Performed

### 1. Remove Duplicates
- Dropped duplicate rows to ensure each entry (movie/TV show) appears only once.

### 2. Handle Placeholder Values
- Replaced common placeholder values such as:
  - `"NA"`, `"N/A"`, `"na"`, `"n/a"`, `"unknown"`, `"Unknown"`, `""`
- Converted them into proper **NaN** values.

### 3. Drop Incomplete Rows
- Removed rows missing **critical information**:
  - `title`, `director`, `cast`, `country`, `duration`, `date_added`, `rating`

### 4. Standardize Dates
- Converted `date_added` column to `datetime` format.
- Extracted `year_added` and `month_added` for easier analysis.

### 5. Clean Ratings
- Stripped extra spaces in `rating` values (e.g., `" PG "` → `"PG"`).

### 6. Normalize Duration
- Split `duration` into two columns:
  - `duration_int`: numeric value (e.g., `90`, `2`)
  - `duration_type`: normalized unit (`Minutes` or `Seasons`)
- Ensured consistent casing (`Minutes` and `Seasons` only).

### 7. Handle Multiple Values
- Converted:
  - `country` → list of countries
  - `listed_in` (genres) → list of categories

### 8. Standardize Text Columns
- Trimmed whitespace and standardized casing for:
  - `title`, `director`, `cast`

### 9. Clean Descriptions
- Created `description_clean` (lowercased, stripped of spaces).
- Dropped the old `description` column.

### 10. Exploded Dataset
- Created an **exploded version**:
  - Each `country` and each `genre` gets its own row.
  - Useful for granular analysis (e.g., counting per country/genre).

---

##  Output Files

1. **`netflix_cleaned.csv`**
   - Structured dataset (lists kept as lists).
   - Good for general analysis.

2. **`netflix_cleaned_exploded.csv`**
   - Exploded dataset (rows repeated per country/genre).
   - Useful for country-level or genre-level insights.

---

##  Summary
- Duplicates removed  
- Placeholder values cleaned  
- Critical missing rows dropped  
- Dates standardized (with year & month)  
- Ratings cleaned  
- Duration normalized (Minutes / Seasons)  
- Multi-value fields handled (`country`, `listed_in`)  
- Text standardized  
- Descriptions cleaned  
- Two final CSVs saved for different analysis needs  

---
