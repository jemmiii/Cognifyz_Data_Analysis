import pandas as pd, matplotlib.pyplot as plt, os
os.makedirs("../Output_Charts", exist_ok=True)

df = pd.read_csv("C:/Users/JEMIN/OneDrive/Desktop/Cognifyz_Data_Analysis/Dataset.csv")
plt.figure(figsize=(6,4))
plt.scatter(df['Longitude'], df['Latitude'], alpha=0.3)
plt.title("Restaurant Locations")
plt.xlabel("Longitude"); plt.ylabel("Latitude")
plt.tight_layout(); plt.savefig("../Output_Charts/geo_map.png"); plt.show()
