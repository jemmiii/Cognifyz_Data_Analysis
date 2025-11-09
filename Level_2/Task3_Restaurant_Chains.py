import pandas as pd, matplotlib.pyplot as plt, seaborn as sns, os
os.makedirs("../Output_Charts", exist_ok=True)

df = pd.read_csv("C:/Users/JEMIN/OneDrive/Desktop/Cognifyz_Data_Analysis/Dataset.csv")
chains = df['Restaurant Name'].value_counts()
chains = chains[chains > 1].head(10)

print("Top Restaurant Chains:\n", chains)
sns.barplot(y=chains.index, x=chains.values, palette="viridis")
plt.title("Top Restaurant Chains")
plt.tight_layout(); plt.savefig("../Output_Charts/chains.png"); plt.show()
