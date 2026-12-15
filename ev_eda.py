import pandas as pd

# 1. Load the raw Kaggle CSV file into a Pandas DataFrame (table)
df = pd.read_csv("Electric_Vehicle_Population_Data.csv")

# 2. Check dataset dimensions (rows, columns) and column data types
print("Shape:", df.shape)
print(df.info())

# 3. Count missing values in every column
print(df.isnull().sum())

# 4. Remove exact duplicate rows so vehicles aren't double-counted
df = df.drop_duplicates()

# 5. Drop rows where essential identifiers (Make, Model, State) are missing
df = df.dropna(subset=["Make", "Model", "State"])

# 6. Fill missing Electric Range values with the median
df["Electric Range"] = df["Electric Range"].fillna(df["Electric Range"].median())

# 7. Filter data to focus on Model Years from 2011 to 2024
df["Model Year"] = df["Model Year"].astype(int)
df = df[(df["Model Year"] >= 2011) & (df["Model Year"] <= 2024)]

# 8. Standardize text formatting (strip extra spaces, uppercase state codes)
df["Make"] = df["Make"].str.strip().str.upper()
df["State"] = df["State"].str.strip().str.upper()

# 9. Key Insight 1: BEV vs. PHEV percentage share
ev_type_share = df["Electric Vehicle Type"].value_counts(normalize=True) * 100
print("\nEV Type Share (%):\n", ev_type_share.round(2))

# 10. Key Insight 2: Top 10 Vehicle Makes (Manufacturers)
top_makes = df["Make"].value_counts().head(10)
print("\nTop 10 Makes:\n", top_makes)

# 11. Key Insight 3: Top 5 States by EV adoption
top_states = df["State"].value_counts().head(5)
print("\nTop 5 States:\n", top_states)

# 12. Key Insight 4: Overall average electric range (in miles)
avg_range = df["Electric Range"].mean()
print(f"\nAverage Electric Range: {avg_range:.2f} miles")

# 13. Key Insight 5: Year-over-year EV adoption trend
yearly_trend = df.groupby("Model Year").size()
print("\nVehicles by Model Year:\n", yearly_trend)

# 14. Export the cleaned dataset to CSV for dashboarding
df.to_csv("cleaned_ev_data.csv", index=False)
