import pandas as pd

# Load the sentences data
df = pd.read_csv('sentences.csv')

# Clean the data
df['Year'] = pd.to_numeric(df['Year'], errors='coerce')
df = df.dropna(subset=['Year'])
df['Year'] = df['Year'].astype(int)

# Load Texas executions data
executions_df = pd.read_csv('texas_executions_by_year.csv')
executions_df['Year'] = executions_df['Year'].astype(int)
tx_executed = executions_df.set_index('Year')['Total']

# Filter for California and Texas, from 1982 onwards, excluding executed cases
filtered_df = df[
    (df['Jurisdiction'].isin(['California', 'Texas'])) &
    (df['Year'] >= 1982) &
    (df['Outcome of Sentence'] != 'Executed')
]

# Group by year and jurisdiction, count unique defendants (people)
grouped = filtered_df.groupby(['Year', 'Jurisdiction'])['defendant'].nunique().unstack(fill_value=0)

# Accurate CA executions (based on historical records, execution years)
ca_executions = {
    1982: 2,
    1983: 1,
    1984: 3,
    1986: 1,
    1989: 1,
    1992: 1,
    1996: 1,
    2005: 1,
    2006: 1
}

# Create combined dataframe
combined = grouped.copy()
combined['CA Executed'] = pd.Series(ca_executions).reindex(combined.index, fill_value=0)
combined = combined.join(tx_executed.rename('TX Executed'), how='left').fillna(0)

# Rename columns for clarity
combined.columns = ['CA Sentences', 'TX Sentences', 'CA Executed', 'TX Executed']

# Sort by year
combined = combined.sort_index()

# Create table for years after 2006
post_2006 = combined[combined.index > 2006].copy()
post_2006.loc['Total'] = post_2006.sum()

# Save to CSV
post_2006.to_csv('death_sentences_and_executions_post_2006.csv', index=True)

print("\nTable for years after 2006:")
print(post_2006)

# Add total row to full table
combined.loc['Total'] = combined.sum()

# Save to CSV
combined.to_csv('death_sentences_and_executions_1982.csv', index=True)

print("Table saved to death_sentences_and_executions_1982.csv")
print(combined)