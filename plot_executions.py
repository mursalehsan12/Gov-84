import pandas as pd
import matplotlib.pyplot as plt

# Load and clean sentences.csv
sentences_path = "/Users/mursalehsan/Desktop/Gov 84/sentences.csv"
df_sentences = pd.read_csv(sentences_path)

# Clean data
df_sentences.columns = df_sentences.columns.str.strip()  # Strip whitespace from column names
df_sentences = df_sentences.dropna(subset=['Year'])  # Drop rows with missing Year
df_sentences['Year'] = pd.to_numeric(df_sentences['Year'], errors='coerce').astype(int)
df_sentences = df_sentences.drop_duplicates()  # Remove duplicates
df_sentences['Races'] = df_sentences['Races'].str.strip()  # Clean race column
df_sentences['Gender'] = df_sentences['Gender'].str.strip()
df_sentences['Jurisdiction'] = df_sentences['Jurisdiction'].str.strip()

# Filter for Texas sentences
df_sentences_tx = df_sentences[df_sentences['Jurisdiction'] == 'Texas']

# Filter for California sentences
df_sentences_ca = df_sentences[df_sentences['Jurisdiction'] == 'California']

# Find the earliest year that both have data
tx_years = set(df_sentences_tx['Year'].unique())
ca_years = set(df_sentences_ca['Year'].unique())
common_years = tx_years & ca_years
if common_years:
    min_common_year = min(common_years)
    df_sentences_tx = df_sentences_tx[df_sentences_tx['Year'] >= min_common_year]
    df_sentences_ca = df_sentences_ca[df_sentences_ca['Year'] >= min_common_year]
else:
    min_common_year = None

print(f"Filtering from year {min_common_year} onwards where both states have data.")

# Sort by year ascending
df_sentences_tx = df_sentences_tx.sort_values('Year')
df_sentences_ca = df_sentences_ca.sort_values('Year')

# Save cleaned data
df_sentences_tx.to_csv("/Users/mursalehsan/Desktop/Gov 84/cleaned_sentences_texas.csv", index=False)
print("Cleaned Texas sentences saved to cleaned_sentences_texas.csv")

df_sentences_ca.to_csv("/Users/mursalehsan/Desktop/Gov 84/cleaned_sentences_california.csv", index=False)
print("Cleaned California sentences saved to cleaned_sentences_california.csv")

# Original executions code continues...

url = "https://www.tdcj.texas.gov/death_row/dr_executions_by_year.html"
tables = pd.read_html(url)

print("Number of tables found:", len(tables))
for i, t in enumerate(tables):
    print(f"\nTABLE {i}")
    print(t.head())

# The table is executions by year with race breakdown
df = tables[0]

# Columns: 0: Year, 1: White, 3: Black, 5: Hispanic, 7: Other, 9: Total
df = df.iloc[:, [0, 1, 3, 5, 7, 9]]
df.columns = ["Year", "White", "Black", "Hispanic", "Other", "Total"]

df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
df["White"] = pd.to_numeric(df["White"], errors="coerce")
df["Black"] = pd.to_numeric(df["Black"], errors="coerce")
df["Hispanic"] = pd.to_numeric(df["Hispanic"], errors="coerce")
df["Other"] = pd.to_numeric(df["Other"], errors="coerce")
df["Total"] = pd.to_numeric(df["Total"], errors="coerce")
df = df.dropna()

# Fill missing years with 0 executions
full_years = pd.DataFrame({'Year': range(int(df['Year'].min()), int(df['Year'].max()) + 1)})
df = full_years.merge(df, on='Year', how='left').fillna(0)

print(df)

df.to_csv("texas_executions_by_year.csv", index=False)

# Plot total executions by year
plt.figure(figsize=(10, 5))
plt.plot(df["Year"], df["Total"], color='darkblue', linewidth=2)
plt.xlabel("Year")
plt.ylabel("Executions")
plt.title("Texas Executions by Year (1982–2026)")
plt.grid(True, alpha=0.3)
plt.xlim(df["Year"].min(), df["Year"].max())
plt.tight_layout()
plt.savefig("/Users/mursalehsan/Desktop/Gov 84/texas_executions_by_year_plot.png")
print("Saved plot to /Users/mursalehsan/Desktop/Gov 84/texas_executions_by_year_plot.png")

# Plot executions by race (totals)
race_totals = df[["White", "Black", "Hispanic", "Other"]].sum()
plt.figure(figsize=(8, 6))
colors = ['#4e79a7', '#f28e2c', '#e15759', '#76b7b2']  # New color palette
race_totals.plot(kind='bar', color=colors)
plt.xlabel("Race")
plt.ylabel("Total Executions")
plt.title("Total Texas Executions by Race (1982-2026)")
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig("/Users/mursalehsan/Desktop/Gov 84/texas_executions_by_race_bar.png")
print("Saved bar plot to /Users/mursalehsan/Desktop/Gov 84/texas_executions_by_race_bar.png")

# Additional chart: Compare 1982 and 2006 by race
df_compare = df[df['Year'].isin([1982, 2006])].set_index('Year')[["White", "Black", "Hispanic", "Other"]]
df_compare.plot(kind='bar', figsize=(8, 6), color=colors)
plt.xlabel("Year")
plt.ylabel("Executions")
plt.title("Executions by Race: 1982 vs 2006")
plt.legend(title="Race")
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig("/Users/mursalehsan/Desktop/Gov 84/texas_executions_1982_vs_2006.png")
print("Saved comparison chart to /Users/mursalehsan/Desktop/Gov 84/texas_executions_1982_vs_2006.png")

# Additional chart: Executions from 2006 to 2026
df_post2006 = df[df['Year'] >= 2006]
plt.figure(figsize=(10, 5))
plt.plot(df_post2006["Year"], df_post2006["Total"], color='darkblue', linewidth=2)
plt.xlabel("Year")
plt.ylabel("Executions")
plt.title("Texas Executions by Year (2006–2026)")
plt.grid(True, alpha=0.3)
plt.xlim(df_post2006["Year"].min(), df_post2006["Year"].max())
plt.tight_layout()
plt.savefig("/Users/mursalehsan/Desktop/Gov 84/texas_executions_2006_to_2026.png")
print("Saved chart to /Users/mursalehsan/Desktop/Gov 84/texas_executions_2006_to_2026.png")