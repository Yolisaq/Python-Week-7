# 📊 Assignment 7: Analyzing Data with Pandas and Visualizing Results with Matplotlib

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-data%20analysis-lightgrey?logo=pandas&logoColor=black)
![Matplotlib](https://img.shields.io/badge/Matplotlib-visualization-orange?logo=matplotlib&logoColor=white)

## 🌟 Overview
This project demonstrates data analysis and visualization using the **IRIS dataset** from the UCI Machine Learning Repository. The analysis is performed using **Python**, with **pandas** for data manipulation and **matplotlib** for visualizations.

---

## 📁 Dataset
- **Name:** IRIS
- **Source:** [UCI Machine Learning Repository](https://archive.ics.uci.edu/ml/datasets/iris)
- **Description:** The dataset contains 150 samples of iris flowers from three species: `Iris-setosa`, `Iris-versicolor`, and `Iris-virginica`. Each sample includes the following features:
  - 🌸 `sepal_length` (cm)
  - 🌸 `sepal_width` (cm)
  - 🌸 `petal_length` (cm)
  - 🌸 `petal_width` (cm)
  - 🏷️ `species` (class label)

---

## 🛠️ Tasks

### 1️⃣ Load and Explore the Dataset
- Load the CSV file (`iris.data.csv`) into a pandas DataFrame.
- Display the first 5 rows of the dataset.
- Check dataset info and identify missing values.
- Handle missing values (if any).

### 2️⃣ Basic Data Analysis
- Generate a statistical summary using `describe()`.
- Group data by species to calculate mean petal length.
- 🔎 **Observations:**
  - `Iris-virginica` generally has the longest petals.
  - `Iris-setosa` generally has the shortest petals.
  - Petal length is a key feature for distinguishing species.

### 3️⃣ Data Visualization
- 📈 **Line Chart:** Cumulative petal length over dataset index.  
  ![Line Chart](gifs/line_chart.gif)  

- 📊 **Bar Chart:** Average petal length per species.  
  ![Bar Chart](gifs/bar_chart.gif)  

- 📉 **Histogram:** Distribution of sepal length.  
  ![Histogram](gifs/histogram.gif)  

- 🌺 **Scatter Plot:** Sepal length vs petal length, color-coded by species.  
  ![Scatter Plot](gifs/scatter_plot.gif)  

> 💡 *Replace [`gifs/*.gif`](https://github.com/Yolisaq/Python-Week-7.git) with your actual GIF file paths or GitHub-hosted URLs.*

---

## ⚙️ How to Run
1. Ensure Python is installed (version 3.8+ recommended)
2. Install required libraries:
```bash
pip install pandas matplotlib
