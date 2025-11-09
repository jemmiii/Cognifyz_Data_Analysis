import pandas as pd, matplotlib.pyplot as plt, seaborn as sns, os
os.makedirs("../Output_Charts", exist_ok=True)

df = pd.read_csv("C:/Users/JEMIN/OneDrive/Desktop/Cognifyz_Data_Analysis/Dataset.csv")
city_counts = df['City'].value_counts()
avg_ratings = df.groupby('City')['Aggregate rating'].mean().sort_values(ascending=False)

print("City with most restaurants:", city_counts.idxmax())
print("City with highest avg rating:", avg_ratings.idxmax())

sns.barplot(x=avg_ratings.head(10).index, y=avg_ratings.head(10).values, palette="plasma")
plt.xticks(rotation=45)
plt.title("Top 10 Cities by Average Rating")
plt.tight_layout(); plt.savefig("../Output_Charts/city_ratings.png"); plt.show()
