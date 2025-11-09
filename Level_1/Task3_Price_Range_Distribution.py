import pandas as pd, matplotlib.pyplot as plt, seaborn as sns, os
os.makedirs("../Output_Charts", exist_ok=True)

df = pd.read_csv("C:/Users/JEMIN/OneDrive/Desktop/Cognifyz_Data_Analysis/Dataset.csv")
sns.countplot(x="Price range", data=df, palette="coolwarm")

plt.title("Distribution of Price Ranges")
plt.xlabel("Price Range (1–4)")
plt.ylabel("Number of Restaurants")
plt.tight_layout(); plt.savefig("../Output_Charts/price_range.png"); plt.show()
