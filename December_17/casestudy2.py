# Case Study 2: Problem Statement Using the car_crashes dataset: 
# 1. Create a NumPy array of total crashes from the dataset. (2 M) 
# 2. Create a Series for alcohol-related crashes (alcohol). (5 M) 
# 3. Check for missing values and fill missing entries in not_distracted using the column mean. (5 M) 
# 4. Select all rows where speeding rate is greater than median. (5 M) 
# 5. Plot a scatter plot of alcohol vs speeding. (8 M) 

# %matplotlib inline

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

df = sns.load_dataset("car_crashes")
df.head()

#1. Create a NumPy array of total crashes from the dataset. (2 M) 

total_crashes = df['total'].to_numpy()
print("NumPy Array - total_crashes:\n", total_crashes[:10])

# 2. Create a Series for alcohol-related crashes (alcohol). (5 M) 

alcohol_series = df["alcohol"]
print("\nAlcohol Series:\n", alcohol_series.head())
print("Type:", type(alcohol_series))

# 3. Check for missing values and fill missing entries in not_distracted using the column mean. (5 M)
missing = df.isnull().sum()
print(missing)

mean_nd = df["not_distracted"].mean()
df["not_distracted"] = df["not_distracted"].fillna(mean_nd)

# 4. Rows where speeding > median
high_speeding = df[df["speeding"] > df["speeding"].median()]
print(high_speeding)

# 5. Scatter plot: alcohol vs speeding
plt.scatter(df["speeding"], df["alcohol"])
plt.xlabel("Speeding")
plt.ylabel("Alcohol")
plt.title("Alcohol vs Speeding")
plt.show()