# E-Commerce Sales Analysis

**WeIntern Data Science Internship · Week 1**  
**Author:** Chalasani Kireeti, Data Science Intern

## Objective

For Week 1, I cleaned a synthetic e-commerce dataset and used the delivered orders to see how sales varied by month, product category, city, and payment method.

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

The cleaned CSV has 100,000 orders and 20 columns. It covers 1 January 2020 to 29 December 2024 and includes order and customer IDs, products, prices, quantities, payments, status, and location. The raw demo has 30 extra rows added to test the cleaning steps.

The source is Rohit Kumar’s [Amazon Sales Dataset on Kaggle](https://www.kaggle.com/datasets/rohiteng/amazon-sales-dataset), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). I used Google Colab, Python, pandas, and Matplotlib.

## What I checked

I checked both CSVs for blanks, duplicates, invalid dates, and out-of-range numbers. Keeping the first row for each order ID removed the 30 test rows and reproduced the cleaned CSV. Six of those rows were exact duplicates. Neither CSV had blank cells.

I calculated revenue from the recorded totals for delivered orders, including tax and shipping. The dataset does not specify a currency. I kept the customer, product, and city labels as recorded. Some IDs have more than one customer name, and some city names are reused across countries, so those results need care.

## What I found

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

## Run locally

Download or clone the repository, open a terminal in its root directory, and run the following with Python 3.12.

```bash
python -m pip install -r requirements.txt
python notebooks/week1_analysis.py
```

The script checks that cleaning the raw CSV reproduces the cleaned file, then prints the sales figures. For the cleaning counts in this submission, use the script output. The original Colab notebook still shows results from an earlier run.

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
