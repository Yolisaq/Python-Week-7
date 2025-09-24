# ---------------------------------------------
# Assignment: Analyzing Data with Pandas and Visualizing Results with Matplotlib
# Dataset: IRIS (UCI Machine Learning Repository)
# ---------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# Task 1: Load and Explore the Dataset
# -------------------------------

# Column names for the Iris dataset
columns = ["sepal_length", "sepal_width", "petal_length", "petal_width", "species"]

try:
    # Load iris.data.csv (main dataset)
    df = pd.read_csv("iris.data.csv", header=None, names=columns)

    print("✅ Dataset loaded successfully!")
    print("\nFirst 5 rows of the dataset:")
    print(df.head())

    print("\nDataset Info:")
    print(df.info())

    print("\nMissing values per column:")
    print(df.isnull().sum())

    # Drop missing values (if any)
    df = df.dropna()

except FileNotFoundError:
    print("❌ File not found. Please check your CSV file names.")

# -------------------------------
# Task 2: Basic Data Analysis
# -------------------------------

print("\n📊 Statistical Summary:")
print(df.describe())

# Group by species and compute mean petal length
grouped = df.groupby("species")["petal_length"].mean()
print("\n🌸 Mean Petal Length per Species:")
print(grouped)

print("\n🔎 Observations:")
print("- Iris-virginica generally has the longest petals.")
print("- Iris-setosa generally has the shortest petals.")
print("- Petal length is a key distinguishing feature between species.")

# -------------------------------
# Task 3: Data Visualization
# -------------------------------

plt.style.use("seaborn-v0_8")  # nicer style

# 1. Line chart (trend example: cumulative petal length)
df["cumulative_petal_length"] = df["petal_length"].cumsum()
plt.figure(figsize=(8, 5))
plt.plot(df.index, df["cumulative_petal_length"], label="Cumulative Petal Length")
plt.title("Line Chart: Cumulative Petal Length")
plt.xlabel("Index")
plt.ylabel("Cumulative Petal Length")
plt.legend()
plt.show()

# 2. Bar chart (average petal length per species)
plt.figure(figsize=(8, 5))
grouped.plot(kind="bar", color="skyblue")
plt.title("Bar Chart: Average Petal Length per Species")
plt.xlabel("Species")
plt.ylabel("Average Petal Length (cm)")
plt.show()

# 3. Histogram (distribution of sepal length)
plt.figure(figsize=(8, 5))
plt.hist(df["sepal_length"], bins=20, color="green", edgecolor="black")
plt.title("Histogram: Sepal Length Distribution")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Frequency")
plt.show()

# 4. Scatter plot (sepal length vs petal length)
plt.figure(figsize=(8, 5))
for species in df["species"].unique():
    subset = df[df["species"] == species]
    plt.scatter(subset["sepal_length"], subset["petal_length"], label=species)
plt.title("Scatter Plot: Sepal Length vs Petal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.legend()
plt.show()
