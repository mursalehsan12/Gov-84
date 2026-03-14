import pandas as pd
import matplotlib.pyplot as plt

url = "https://www.tdcj.texas.gov/death_row/dr_executions_by_year.html"
tables = pd.read_html(url)

print("Number of tables found:", len(tables))
for i, t in enumerate(tables):
    print(f"\nTABLE {i}")
    print(t.head())

# Pick the table that has Year and Executions
df = tables[1]   # change to the correct index after checking the printed tables

df.columns = ["Year", "Executions"]
df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
df["Executions"] = pd.to_numeric(df["Executions"], errors="coerce")
df = df.dropna()

print(df)

df.to_csv("texas_executions_by_year.csv", index=False)

plt.figure(figsize=(10, 5))
plt.plot(df["Year"], df["Executions"], marker="o")
plt.xlabel("Year")
plt.ylabel("Executions")
plt.title("Texas Executions by Year")
plt.tight_layout()

plt.savefig("/Users/mursalehsan/Desktop/Gov 84/texas_executions_by_year_plot.png")
print("Saved plot to /Users/mursalehsan/Desktop/Gov 84/texas_executions_by_year_plot.png")

print("Number of tables found:", len(tables))
for i, t in enumerate(tables):
    print(f"\nTABLE {i}")
    print(t.head())




