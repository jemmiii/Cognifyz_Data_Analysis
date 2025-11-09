import pandas as pd, matplotlib.pyplot as plt, seaborn as sns, os
os.makedirs("../Output_Charts", exist_ok=True)

df = pd.read_csv("C:/Users/JEMIN/OneDrive/Desktop/Cognifyz_Data_Analysis/Dataset.csv")
delivery_percent = df['Has Online delivery'].value_counts(normalize=True)*100

print("Online Delivery Percentage:\n", delivery_percent.round(2))
sns.boxplot(x='Has Online delivery', y='Aggregate rating', data=df, palette="Set2")

plt.title("Average Ratings vs Online Delivery")
plt.tight_layout(); plt.savefig("../Output_Charts/online_delivery.png"); plt.show()
