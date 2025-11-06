import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# --- Sample data (based on India's 2022 age distribution) ---
data = {
    "Age Group": ["0–20 Years", "21–64 Years", "65+ Years"],
    "Population (Mn)": [512, 807, 98],
    "Percentage": [36.1, 57.0, 6.9]
}

df = pd.DataFrame(data)

# --- Visualization ---
sns.set_theme(style="whitegrid")
plt.figure(figsize=(8, 6))

# Use different colors for age groups
colors = ["#f4d35e", "#00b4d8", "#ff6f91"]

bars = plt.bar(df["Age Group"], df["Population (Mn)"], color=colors, edgecolor='black', alpha=0.9)

# --- Add text labels on top of bars ---
for i, bar in enumerate(bars):
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height() + 10,
        f"{df['Percentage'][i]}%",
        ha='center', va='bottom', fontsize=12, fontweight='bold'
    )

# --- Titles and Labels ---
plt.title("India’s Population Distribution by Age in 2022", fontsize=14, fontweight='bold')
plt.xlabel("Age Group", fontsize=12)
plt.ylabel("Population (in Millions)", fontsize=12)
plt.tight_layout()

# --- Save and show plot ---
plt.savefig("india_age_distribution_2022.png", dpi=300)
plt.show()

print("✅ Chart saved as 'india_age_distribution_2022.png'")
