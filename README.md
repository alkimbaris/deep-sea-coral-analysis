### 📊 Deep Sea Coral Analysis README

```markdown
# Deep Sea Coral Data Analysis & Preprocessing

This project focuses on analyzing raw environmental data (`deep_sea_corals.csv`), performing crucial data preprocessing steps to enhance data quality, and generating key statistical and visual insights.

## 🚀 Features
* **Data Preprocessing & Imputation:** Automatically detects missing values and handles them dynamically—imputing numerical missing fields with the **mean** and categorical fields with the **mode**.
* **Data Visualization:** Generates clean histogram plots using **Matplotlib** to analyze the distribution and frequency of numerical attributes.
* **Categorical Encoding:** Prepares the dataset for potential machine learning models by transforming categorical string variables into numerical values using `cat.codes` (Label Encoding).
* **Statistical Exploration:** Computes descriptive statistics and central tendency metrics using Pandas and NumPy to understand the dataset's structure.

## 🛠️ Tech Stack
* Python 3.x
* **Pandas:** Data manipulation and analysis
* **NumPy:** Mathematical operations
* **Matplotlib:** Data visualization

## 💻 Installation & Setup
Install the required dependencies via pip before running the script:

```bash
pip install pandas numpy matplotlib