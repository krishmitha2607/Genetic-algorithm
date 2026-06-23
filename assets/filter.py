import pandas as pd

# === CONFIGURATION ===
input_file = "papers.csv"
output_file = "filtered.csv"
columns_to_search = ["Author Keywords", "Index Keywords"]  # Columns to check
search_term = "timetable"

# === READ CSV ===
df = pd.read_csv(input_file)

# === FILTER ROWS ===
# Check if search term exists in ANY of the specified columns
mask = df[columns_to_search[0]].str.contains(search_term, case=False, na=False)
for col in columns_to_search[1:]:
    mask |= df[col].str.contains(search_term, case=False, na=False)

filtered_df = df[mask]

# === SAVE RESULT ===
filtered_df.to_csv(output_file, index=False)

print(f"Found {len(filtered_df)} matching rows. Saved to '{output_file}'.")
