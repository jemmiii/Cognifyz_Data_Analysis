import pandas as pd, matplotlib.pyplot as plt, seaborn as sns, os
os.makedirs("../Output_Charts", exist_ok=True)

df = pd.read_csv("C:/Users/JEMIN/OneDrive/Desktop/Cognifyz_Data_Analysis/Dataset.csv")
cuisines = df['Cuisines'].dropna().str.split(',').explode().str.strip()
top3 = cuisines.value_counts().head(3)
percent = (top3 / len(df))*100

print("Top 3 Cuisines:\n", top3)
print("\nPercentages:\n", percent)

sns.barplot(x=top3.index, y=top3.values, palette="mako")
plt.title("Top 3 Most Common Cuisines")
plt.ylabel("Count")
plt.tight_layout(); plt.savefig("../Output_Charts/top_cuisines.png"); plt.show()
