# E-Commerce Sales Analysis

**WeIntern Data Science Internship · Week 1**  
**Author:** Chalasani Kireeti, Data Science Intern

## Objective

Audit and clean a synthetic e-commerce dataset, measure delivered sales performance, and summarize revenue, customer ID, payment and location patterns for review.

## Submission files

| Deliverable | File |
| --- | --- |
| Raw dataset with appended cleaning examples | [Amazon_dirty_demo.csv](data/raw/Amazon_dirty_demo.csv) |
| Cleaned dataset used for analysis | [amazon_cleaned.csv](data/cleaned/amazon_cleaned.csv) |
| Reproducible analysis | [Python script](notebooks/week1_analysis.py) · [Original Google Colab notebook](https://colab.research.google.com/drive/1ujRhBhA5ki8MtAsE8Ja-c52vx7EOUEft) |
| Visuals | [Charts](outputs/charts) · [Dashboard](outputs/dashboard/sales_dashboard.jpeg) |
| Final report | [PDF](reports/final_report.pdf) · [Editable Word report](reports/week1_weintern.docx) |
| Presentation | [PowerPoint](reports/week1_presentation.pptx) |

![Delivered-sales dashboard with monthly revenue, category revenue, top cities, and payment mix](outputs/dashboard/sales_dashboard.jpeg)

## Data and tools

The cleaned file contains 100,000 synthetic orders and 20 columns covering order and customer identifiers, products, prices, quantities, payments, delivery status and location. Order dates span 1 January 2020 to 29 December 2024. The raw demo contains the same original orders plus 30 appended test records. Both CSV files are the supplied versions. Each row represents one order record. The cleaned file has one row per order ID.

Dataset credit goes to Rohit Kumar (rohiteng) for the [Amazon Sales Dataset on Kaggle](https://www.kaggle.com/datasets/rohiteng/amazon-sales-dataset), listed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The raw demo adds test records, and the cleaned file removes them. The project uses Python, pandas, Google Colab and Matplotlib.

## Method and findings

1. Profile both files for missing cells, exact duplicates, repeated order IDs, date validity and numeric bounds.
2. Keep the first row for each order ID in the raw demo and verify that the result matches the supplied cleaned file. This removes 30 appended records, including six exact duplicates. Both supplied files have zero missing cells.
3. Keep ambiguous customer, product and city labels in the dataset. Flag their limitations in the analysis.
4. Filter to Delivered orders and aggregate sales by month, category, product, payment method, city and customer ID. Revenue is the sum of recorded order amounts, including tax and shipping. The dataset does not specify a currency.

| KPI | Result |
| --- | ---: |
| Delivered revenue | 68,372,677.10 |
| Delivered orders | 74,628 |
| Average delivered order value | 916.18 |
| Units in delivered orders | 223,759 |

- Annual revenue stayed between 13.50 million and 13.93 million. August 2020 was the highest month at 1.26 million.
- Electronics led category revenue at 11.66 million, about 1.5% above Sports & Outdoors. Electric Kettle led product revenue, and Board Game led unit volume.
- Repeat customer IDs accounted for 77.68% of delivered revenue. Credit Card accounted for 35.00%.
- Charlotte recorded 3,845 delivered orders. Pending orders made up 4.10% of the full dataset.
- Reused city labels and inconsistent customer names and product categories limit how far these synthetic patterns can be interpreted.

## Run locally

Download or clone the repository, open a terminal in its root directory, and run the following with Python 3.12.

```bash
python -m pip install -r requirements.txt
python notebooks/week1_analysis.py
```

The script reads both included CSVs, verifies that the cleaning step reproduces the supplied cleaned file, and prints the audit and sales metrics. It requires no dataset download or sign-in. The linked Colab notebook retains its original saved outputs, including cleaning counts from an earlier run. The repository script recomputes those counts from the two submitted CSVs. The charts and dashboard from the report are included as image files.

## Folder structure

```text
data/
  raw/Amazon_dirty_demo.csv
  cleaned/amazon_cleaned.csv
notebooks/week1_analysis.py
outputs/
  charts/
  dashboard/sales_dashboard.jpeg
reports/
  final_report.pdf
  week1_weintern.docx
  week1_presentation.pptx
README.md
requirements.txt
```
