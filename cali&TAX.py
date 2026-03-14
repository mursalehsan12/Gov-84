import pandas as pd

# load file
df = pd.read_csv("sentences.csv")

# keep only California and Texas
tx_ca = df[df["Jurisdiction"].isin(["California", "Texas"])].copy()

# clean year
tx_ca["Year"] = pd.to_numeric(tx_ca["Year"], errors="coerce")
tx_ca = tx_ca.dropna(subset=["Year"])
tx_ca["Year"] = tx_ca["Year"].astype(int)

# count death sentences by year and state
sentenced_by_year = (
    tx_ca.groupby(["Year", "Jurisdiction"])
         .size()
         .reset_index(name="Sentenced_to_Death")
         .sort_values(["Year", "Jurisdiction"])
)

print(sentenced_by_year)

# optional: save
sentenced_by_year.to_csv("tx_ca_sentenced_by_year.csv", index=False)



import pandas as pd

df = pd.read_csv("sentences.csv")

tx_ca = df[df["Jurisdiction"].isin(["California", "Texas"])].copy()
tx_ca["Year"] = pd.to_numeric(tx_ca["Year"], errors="coerce")
tx_ca = tx_ca.dropna(subset=["Year"])
tx_ca["Year"] = tx_ca["Year"].astype(int)

sentenced_wide = (
    tx_ca.groupby(["Year", "Jurisdiction"])
         .size()
         .unstack(fill_value=0)
         .reset_index()
         .sort_values("Year")
)

print(sentenced_wide)

# optional: save
sentenced_wide.to_csv("tx_ca_sentenced_by_year_wide.csv", index=False)


import pandas as pd

df = pd.read_csv("sentences.csv")

# keep only California and Texas
tx_ca = df[df["Jurisdiction"].isin(["California", "Texas"])].copy()

# clean year
tx_ca["Year"] = pd.to_numeric(tx_ca["Year"], errors="coerce")
tx_ca = tx_ca.dropna(subset=["Year"])
tx_ca["Year"] = tx_ca["Year"].astype(int)

# total sentenced by year
sentenced = (
    tx_ca.groupby(["Year", "Jurisdiction"])
         .size()
         .reset_index(name="Sentenced_to_Death")
)

# total executed by year
executed = (
    tx_ca[tx_ca["Outcome of Sentence"] == "Executed"]
    .groupby(["Year", "Jurisdiction"])
    .size()
    .reset_index(name="Executed")
)

# merge together
summary = pd.merge(
    sentenced,
    executed,
    on=["Year", "Jurisdiction"],
    how="left"
)

summary["Executed"] = summary["Executed"].fillna(0).astype(int)
summary = summary.sort_values(["Year", "Jurisdiction"])

print(summary)

# optional: save
summary.to_csv("tx_ca_sentenced_and_executed_by_year.csv", index=False)

import pandas as pd

df = pd.read_csv("sentences.csv")

tx_ca = df[df["Jurisdiction"].isin(["California", "Texas"])].copy()
tx_ca["Year"] = pd.to_numeric(tx_ca["Year"], errors="coerce")
tx_ca = tx_ca.dropna(subset=["Year"])
tx_ca["Year"] = tx_ca["Year"].astype(int)

# sentenced counts
sentenced = (
    tx_ca.groupby(["Year", "Jurisdiction"])
         .size()
         .unstack(fill_value=0)
         .add_prefix("Sentenced_")
)

# executed counts
executed = (
    tx_ca[tx_ca["Outcome of Sentence"] == "Executed"]
    .groupby(["Year", "Jurisdiction"])
    .size()
    .unstack(fill_value=0)
    .add_prefix("Executed_")
)

# combine
final_table = (
    pd.concat([sentenced, executed], axis=1)
      .fillna(0)
      .astype(int)
      .reset_index()
      .sort_values("Year")
)

print(final_table)

# optional: save
final_table.to_csv("tx_ca_sentenced_executed_wide.csv", index=False)




import pandas as pd

# load data
df = pd.read_csv("sentences.csv")

# keep only California and Texas
tx_ca = df[df["Jurisdiction"].isin(["California", "Texas"])].copy()

# keep only executions
executed = tx_ca[tx_ca["Outcome of Sentence"] == "Executed"].copy()

# count total executed by state
executed_counts = (
    executed.groupby("Jurisdiction")["defendant"]
    .nunique()
    .reset_index(name="Number_Executed")
    .sort_values("Jurisdiction")
)

print(executed_counts)

# optional: save
executed_counts.to_csv("tx_ca_total_executed.csv", index=False)