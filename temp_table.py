import pandas as pd

# Load original sentences.csv
df_sentences = pd.read_csv('sentences.csv')

# Clean and filter
df_sentences.columns = df_sentences.columns.str.strip()
df_sentences = df_sentences.dropna(subset=['Year'])
df_sentences['Year'] = pd.to_numeric(df_sentences['Year'], errors='coerce').astype(int)
df_sentences = df_sentences.drop_duplicates()
df_sentences['Races'] = df_sentences['Races'].str.strip()
df_sentences['Gender'] = df_sentences['Gender'].str.strip()
df_sentences['Jurisdiction'] = df_sentences['Jurisdiction'].str.strip()

# Filter for Texas and California, from 1982 onwards
df = df_sentences[df_sentences['Jurisdiction'].isin(['Texas', 'California'])]
df = df[df['Year'] >= 1982]

# Filter out executed cases
df = df[~df['Outcome of Sentence'].str.contains('Executed', na=False, case=False)]
df = df[~df['Current Case Status'].str.contains('Executed', na=False, case=False)]

# Group by Year and Jurisdiction, count sentences
table = df.groupby(['Year', 'Jurisdiction']).size().unstack(fill_value=0)

# Rename columns for clarity
table.columns = ['California', 'Texas']

# Sort by Year
table = table.sort_index()

print("Initial Death Sentences by Year (1982 Onwards, Excluding Executed Cases)")
print(table)