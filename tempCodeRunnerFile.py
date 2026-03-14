import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# =========================================================
# PLOT 1: COUNTY CONCENTRATION IN CALIFORNIA
# Source: ACLU California / Death by Geography
# 10 counties accounted for 83% of California death sentences since 2000
# =========================================================
county_concentration_df = pd.DataFrame({
    "Category": ["Top 10 counties", "Other 48 counties"],
    "Percent_of_CA_Death_Sentences": [83, 17]
})

plt.figure(figsize=(8, 5))
bars = plt.bar(
    county_concentration_df["Category"],
    county_concentration_df["Percent_of_CA_Death_Sentences"],
    color=["#4E79A7", "#D9D9D9"]
)

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 1,
        f"{height:.0f}%",
        ha="center",
        fontsize=11
    )

plt.title("California Death Sentences Are Highly Concentrated by County")
plt.ylabel("Percent of California Death Sentences Since 2000")
plt.xlabel("")
plt.ylim(0, 100)
plt.grid(axis="y", alpha=0.25)
plt.tight_layout()
plt.savefig("plot_1_county_concentration_california.png", dpi=300, bbox_inches="tight")
plt.show()

# =========================================================
# PLOT 2: COUNTY NONUSE IN CALIFORNIA
# Source: ACLU California fact sheet
# 32 of 58 counties had not returned a single death sentence in 10 years
# =========================================================
county_nonuse_df = pd.DataFrame({
    "Category": ["No death sentence in 10 years", "At least one death sentence in 10 years"],
    "Number_of_Counties": [32, 26]
})

county_nonuse_df["Percent"] = county_nonuse_df["Number_of_Counties"] / county_nonuse_df["Number_of_Counties"].sum() * 100

plt.figure(figsize=(8, 5))
bars = plt.bar(
    county_nonuse_df["Category"],
    county_nonuse_df["Number_of_Counties"],
    color=["#59A14F", "#F28E2B"]
)

for i, bar in enumerate(bars):
    height = bar.get_height()
    pct = county_nonuse_df.loc[i, "Percent"]
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 0.8,
        f"{int(height)} counties\n({pct:.1f}%)",
        ha="center",
        fontsize=10
    )

plt.title("Most California Counties Did Not Use the Death Penalty Recently")
plt.ylabel("Number of Counties")
plt.xlabel("")
plt.ylim(0, 38)
plt.grid(axis="y", alpha=0.25)
plt.tight_layout()
plt.savefig("plot_2_county_nonuse_california.png", dpi=300, bbox_inches="tight")
plt.show()

# =========================================================
# PLOT 3: SELF-REINFORCEMENT / INSTITUTIONAL INERTIA
# Source: Baumgartner et al. (PLOS One)
# Actual vs counterfactual death sentences without self-reinforcement
# Harris: 299 actual vs 53 counterfactual
# Los Angeles: 311 actual vs 41 counterfactual
# =========================================================
self_reinforcement_df = pd.DataFrame({
    "County": ["Los Angeles County", "Harris County"],
    "Actual_Death_Sentences": [311, 299],
    "Counterfactual_Without_Self_Reinforcement": [41, 53]
})

x = np.arange(len(self_reinforcement_df))
bar_width = 0.36

plt.figure(figsize=(9, 5))
bars1 = plt.bar(
    x - bar_width/2,
    self_reinforcement_df["Actual_Death_Sentences"],
    width=bar_width,
    color="#4E79A7",
    label="Actual"
)
bars2 = plt.bar(
    x + bar_width/2,
    self_reinforcement_df["Counterfactual_Without_Self_Reinforcement"],
    width=bar_width,
    color="#F28E2B",
    label="Without self-reinforcement"
)

for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width()/2,
            height + 5,
            f"{int(height)}",
            ha="center",
            fontsize=10
        )

plt.xticks(x, self_reinforcement_df["County"])
plt.ylabel("Cumulative Death Sentences")
plt.xlabel("")
plt.title("Death Sentencing Reflects Institutional Self-Reinforcement, Not Just Crime")
plt.legend(frameon=False)
plt.grid(axis="y", alpha=0.25)
plt.tight_layout()
plt.savefig("plot_3_self_reinforcement_la_harris.png", dpi=300, bbox_inches="tight")
plt.show()

# =========================================================
# PLOT 4: CALIFORNIA RACIALIZED SENTENCING DISPARITIES
# Source: Grosso, Fagan et al. statewide California study
# Sentencing odds ratios reported in the summary we discussed
# Black defendants: 4.4 to 5.7 times more likely
# Latinx defendants: 3.7 to 5.0 times more likely
# White-victim effect in charging: 1.6 to 2.3 times more likely
# Here we plot the midpoint of each range for a simple figure
# =========================================================
racial_disparity_df = pd.DataFrame({
    "Measure": [
        "Black defendant\nsentencing odds",
        "Latinx defendant\nsentencing odds",
        "White-victim\ncharging odds"
    ],
    "Midpoint_Odds_Ratio": [
        (4.4 + 5.7) / 2,
        (3.7 + 5.0) / 2,
        (1.6 + 2.3) / 2
    ]
})

plt.figure(figsize=(8.5, 5))
bars = plt.bar(
    racial_disparity_df["Measure"],
    racial_disparity_df["Midpoint_Odds_Ratio"],
    color=["#4E79A7", "#59A14F", "#E15759"]
)

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 0.08,
        f"{height:.2f}x",
        ha="center",
        fontsize=10
    )

plt.axhline(1, color="black", linestyle="--", linewidth=1)
plt.title("Statewide California Evidence of Disparities in Capital Charging and Sentencing")
plt.ylabel("Odds Ratio (midpoint of reported range)")
plt.xlabel("")
plt.ylim(0, 6.5)
plt.grid(axis="y", alpha=0.25)
plt.tight_layout()
plt.savefig("plot_4_california_racial_disparities.png", dpi=300, bbox_inches="tight")
plt.show()

# =========================================================
# OPTIONAL: PRINT THE INPUT TABLES
# =========================================================
print("\nCounty concentration:")
print(county_concentration_df)

print("\nCounty nonuse:")
print(county_nonuse_df)

print("\nSelf-reinforcement:")
print(self_reinforcement_df)

print("\nRacial disparity summary:")
print(racial_disparity_df)