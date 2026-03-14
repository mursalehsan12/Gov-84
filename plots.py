import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# -----------------------------
# Load data
# -----------------------------
ca = pd.read_csv("cleaned_sentences_california.csv")
tx = pd.read_csv("cleaned_sentences_texas.csv")

# Combine
df = pd.concat([ca, tx], ignore_index=True)

# Clean year
df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
df = df.dropna(subset=["Year"]).copy()
df["Year"] = df["Year"].astype(int)

# Keep only California and Texas just in case
df = df[df["Jurisdiction"].isin(["California", "Texas"])].copy()

# Standardize county name
df["County"] = df["Sub Jurisdiction"].fillna("Unknown")

# Make a simple outcome bucket
def simplify_outcome(x):
    if pd.isna(x):
        return "Other/Unknown"
    x = str(x).strip()
    if x == "Executed":
        return "Executed"
    elif x == "Active Death Sentence":
        return "Still on Death Row"
    elif "Exoner" in x:
        return "Exonerated"
    elif "Died" in x:
        return "Died on Death Row"
    elif "Resentenc" in x or "Sentence Overturned" in x or "Removed" in x:
        return "Removed / Resentenced"
    else:
        return "Other/Unknown"

df["Outcome_Group"] = df["Outcome of Sentence"].apply(simplify_outcome)

print(df.head())
print(df["Jurisdiction"].value_counts())
print(df["Outcome_Group"].value_counts())


annual_sentences = (
    df.groupby(["Year", "Jurisdiction"])
      .size()
      .unstack(fill_value=0)
      .sort_index()
)

annual_sentences.plot(marker="o", figsize=(11,6))
plt.title("Death Sentences by Year: California vs Texas")
plt.xlabel("Year of Sentence")
plt.ylabel("Number of Death Sentences")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()