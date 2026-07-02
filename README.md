# 🛒 E-Commerce Sales Analysis (2024)

An end-to-end **exploratory data analysis (EDA)** of one year of online-store
sales. This project walks through the complete data-analyst workflow — loading,
cleaning, analyzing, visualizing, and communicating insights — using Python,
pandas, and Seaborn.

> **Portfolio project by Rickris Mariano.** The dataset is synthetic (generated
> reproducibly by a script) but designed to behave like real sales data,
> including seasonality and a few messy values to demonstrate data cleaning.

---

## 📊 Key Results

| Metric | Value |
|---|---|
| **Total Revenue** | $512,235.53 |
| **Total Orders** | 5,000 |
| **Average Order Value** | $102.45 |
| **Total Units Sold** | 9,407 |

**Top-line insights:**

1. **Electronics** is the #1 category, driving **45.2%** of total revenue.
2. **December** was the strongest month — a clear holiday-season spike.
3. The **Smartwatch** is the single best-selling product by revenue.
4. The **North** region leads in sales.

---

## 📈 Visualizations

### Revenue by Category
![Revenue by Category](images/revenue_by_category.png)

### Monthly Revenue Trend
![Monthly Trend](images/monthly_trend.png)

### Top 10 Products
![Top Products](images/top_products.png)

### Region & Customer Segment
![Region and Segment](images/region_and_segment.png)

---

## 🧰 Tools Used

- **Python 3.11**
- **pandas** — data loading, cleaning, aggregation
- **NumPy** — numeric operations
- **Matplotlib & Seaborn** — visualization
- **Jupyter Notebook** — the analysis environment

---

## 📁 Project Structure

```
ecommerce-sales-analysis/
├── data/
│   └── ecommerce_sales.csv       # the dataset (5,000 orders)
├── notebooks/
│   └── sales_analysis.ipynb      # the main analysis — start here
├── scripts/
│   ├── generate_data.py          # reproducibly generates the dataset
│   ├── build_notebook.py         # builds the notebook structure
│   └── summary_stats.py          # prints the headline numbers
├── images/                       # exported charts
├── requirements.txt              # dependencies
└── README.md
```

---

## ▶️ How to Run It Yourself

```bash
# 1. Install the dependencies
pip install -r requirements.txt

# 2. (Optional) regenerate the dataset
python scripts/generate_data.py

# 3. Open the analysis
jupyter notebook notebooks/sales_analysis.ipynb
```

---

## 🔍 The Analysis Workflow

The notebook demonstrates the full process a data analyst follows:

1. **Load & Inspect** — read the CSV, check shape, types, and quality.
2. **Clean** — remove duplicate rows, handle missing `region` values,
   standardize inconsistent text, add a `total_sales` column.
3. **Analyze & Visualize** — KPIs, revenue by category, monthly trends,
   top products, and breakdowns by region and customer segment.
4. **Communicate** — translate findings into plain-language business
   insights and recommendations.

---

*This project was built as a first data-analytics portfolio piece to
demonstrate practical, job-relevant skills.*
