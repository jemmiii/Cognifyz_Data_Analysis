import pandas as pd, matplotlib.pyplot as plt, seaborn as sns, os
os.makedirs("../Output_Charts", exist_ok=True)

df = pd.read_csv("C:/Users/JEMIN/OneDrive/Desktop/Cognifyz_Data_Analysis/Dataset.csv")
combos = df['Cuisines'].dropna().value_counts().head(10)
print("Top Cuisine Combinations:\n", combos)

sns.barplot(y=combos.index, x=combos.values, palette="crest")
plt.title("Top 10 Cuisine Combinations")
plt.tight_layout(); plt.savefig("../Output_Charts/cuisine_combos.png"); plt.show()
