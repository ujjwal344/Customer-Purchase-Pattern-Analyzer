# Customer Purchase Pattern Analyzer (PS No. 76)

A console-based Python application that reads customer order records from `orders.csv` using **Pandas** and **NumPy**, filters out invalid or negative amounts, and provides monthly spending, category percentage shares, order statistics, and visual charts using **Matplotlib**.

## Student Details

* **Name:** Ujjawal Kumar
* **ERP:** 01333
* **Course:** B.Tech CSE (Data Science) — First Semester
* **University:** Rungta International Skills University

## Features

* Loads and validates `orders.csv` while safely handling missing files.
* Skips rows with non-numeric or negative amounts with clear row-by-row warnings.
* Calculates total monthly spending and identifies the best-performing month with a bar chart.
* Computes category-wise spending share (%) with a pie chart.
* Calculates mean and median order values using NumPy.

## Project Files

* `purchase_analyzer.py` — Main Python script
* `orders.csv` — Sample dataset (4 columns, 8 rows)
* `README.md` — Project documentation
* `ps76_customer_purchase_pattern_analyzer.pdf` — Complete project report

## How to Run

1. Install the required libraries:
   ```bash
   pip install pandas numpy matplotlib
   ```

2. Run the script in the same directory as `orders.csv`:
   ```bash
   python purchase_analyzer.py
   ```