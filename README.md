Here is the `README.md` file for the GitHub repository.

```markdown
# Lab 4: Data Manipulation with Pandas

## Overview
Welcome to Lab 4! In this assignment, you will develop your data manipulation skills using the **Pandas** library. This lab is divided into two parts:
1.  **Part 1:** A guided walkthrough to master data ingestion, cleaning, and time-series slicing.
2.  **Part 2:** A comprehensive "Data Engineer Challenge" where you will build a modular pipeline to process sales transactions.

## Prerequisites
Ensure you have the following Python libraries installed:
```bash
pip install pandas numpy matplotlib

```

---

## Part 1: The Walkthrough (`lab4_part1.py`)

**Goal:** Get comfortable with the basics of Pandas, specifically handling real-world messy data.

**Dataset:** `bikes.csv`

* This dataset contains bicycle usage data from Montreal.
* **Note:** This file is "messy"—it uses semicolons (`;`) instead of commas, contains French characters, and has some empty columns.

**Instructions:**

1. Open `lab4_part1.py`.
2. Complete the walkthrough.
3. You will learn how to:
* Read CSVs with non-standard separators and encodings.
* Parse dates and set them as the DataFrame index.
* Clean "ghost" columns (columns with all `NaN` values).
* Perform time-series slicing (e.g., selecting specific months).
* Create new feature columns using arithmetic.
* Compare data subsets (e.g., Weekend vs. Weekday traffic).



---

## Part 2: The Data Engineer Challenge (`lab4_part2.py`)

**Goal:** Simulate a real-world data engineering task. You are acting as a Data Analyst for an electronics retailer. You have been given raw transaction logs and a product catalog, and your job is to merge them, clean them, and generate insights.

**Datasets:**

* `sales_data.csv`: Raw transaction logs (contains missing values).
* `product_info.csv`: Product metadata (Price, Category, Name).

**The Pipeline:**
You will implement a 10-step pipeline in `lab4_part2.py`. Each step corresponds to a specific function in the file:

1. **Loading:** Load the two CSV files.
2. **Cleaning:** Handle missing values in the `Quantity` column (impute with default values).
3. **Merging:** Join the sales logs with the product catalog using `ProductID` as the key.
4. **Gross Revenue:** Calculate the initial revenue (`Price * Quantity`).
5. **Discount Logic:** Apply business logic to calculate `NetRevenue` (e.g., apply a 10% discount for bulk orders of 2+ items).
6. **Date Extraction:** Convert date strings to datetime objects and extract the Month name.
7. **Filtering:** Create a function to filter data by specific Product Categories (e.g., "Electronics").
8. **Aggregation:** Calculate total sales figures without using `groupby` (summing specific columns).
9. **Outlier Detection:** specific Identify transactions that are statistically anomalous (high revenue outliers).
10. **Export:** Save your findings to a clean CSV report.

**Instructions:**

1. Open `lab4_part2.py`.
2. Implement the logic for all 10 functions.
3. Run the `main()` function to execute your pipeline and verify the output.

---

## Submission

When you have completed both scripts:

1. Ensure both `lab4_part1.py` and `lab4_part2.py` run without errors.
2. The scripts should print the analysis results to the console and generate the required CSV reports (`top_sales_report.csv`, `outliers_report.csv`).
3. Submit your two Python files to the course repository/assignment folder.

**Good luck!**

```

```
