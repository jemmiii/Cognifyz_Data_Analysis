import pandas as pd, matplotlib.pyplot as plt, seaborn as sns, os
os.makedirs("../Output_Charts", exist_ok=True)

df = pd.read_csv("C:/Users/JEMIN/OneDrive/Desktop/Cognifyz_Data_Analysis/Dataset.csv")
avg_votes = df['Votes'].mean().round(2)
common_rating = df['Aggregate rating'].round().value_counts().idxmax()

print("Average Votes:", avg_votes)
print("Most Common Rating Range:", common_rating)

sns.scatterplot(x='Aggregate rating', y='Votes', data=df)
plt.title("Votes vs Ratings")
plt.tight_layout(); plt.savefig("../Output_Charts/reviews_plot.png"); plt.show()
