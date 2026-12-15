<div align="center">

# VINIT QUANTIX
## Sales Data Analytics Dashboard

**An end-to-end data analytics portfolio project**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![SQL](https://img.shields.io/badge/SQL-MySQL-4479A1?logo=mysql&logoColor=white)](https://www.mysql.com/)
[![Excel](https://img.shields.io/badge/Excel-Data_Analysis-217346?logo=microsoft-excel&logoColor=white)](https://www.microsoft.com/microsoft-365/excel)
[![Streamlit](https://img.shields.io/badge/App-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Plotly](https://img.shields.io/badge/Charts-Plotly-3F4F75?logo=plotly&logoColor=white)](https://plotly.com/)

**Turning sales data into meaningful business insights.**

</div>

---

## Project overview

The **Sales Data Analytics Dashboard** is a portfolio project that demonstrates an end-to-end analytics workflow. It uses a sample sales dataset to explore business performance, calculate key metrics, compare regions and product categories, and present findings through an interactive dashboard.

The project brings together **Python, SQL, Excel, Streamlit and Plotly** in one practical workflow.

> **Data disclaimer:** The included dataset is synthetic and was created for learning and demonstration. It does not represent real company transactions or real customer records. All resulting metrics are illustrative.

## Dashboard highlights

- KPI cards for revenue, profit, order count, average order value and profit margin.
- Monthly revenue trend visualization.
- Revenue comparison across sales regions.
- Category contribution and product-level performance charts.
- Interactive filters for region, category, order status and order date.
- Filtered sales records in a data table.
- CSV download for the currently filtered data.
- Developer profile and contact links inside the dashboard.

## Technology stack

| Tool / technology | How it is used |
|---|---|
| Python | Analysis workflow and dashboard logic |
| Pandas | Data loading, filtering, grouping and aggregation |
| NumPy | Numerical operations |
| SQL / MySQL | Relational table design and business queries |
| Microsoft Excel | Workbook-based analysis and summaries |
| Streamlit | Interactive web application |
| Plotly | Interactive charts |
| Matplotlib | Static monthly trend chart |

## Repository structure

```text
Vinit_Sales_Analytics/
├── dashboard/
│   └── app.py
├── dataset/
│   └── sales_data.csv
├── excel/
│   └── sales_analysis_workbook.xlsx
├── python/
│   └── analysis.py
├── reports/
│   └── monthly_trend.png
├── sql/
│   └── sales_analysis.sql
├── .gitignore
├── README.md
└── requirements.txt
```

## Run locally on Windows

### 1. Prerequisites

- Python 3.10 or newer
- Visual Studio Code (recommended)
- Internet connection for installing Python packages

### 2. Download the project

Clone the repository:

```bash
git clone https://github.com/vinitquantix/sales-data-analytics-dashboard.git
cd sales-data-analytics-dashboard
```

Alternatively, download the ZIP from GitHub and extract it.

### 3. Create and activate a virtual environment

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation for the current terminal session, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Launch the dashboard

```bash
streamlit run dashboard/app.py
```

Open `http://localhost:8501` if the browser does not open automatically.

## Run the Python analysis script

From the project root:

```bash
python python/analysis.py
```

The script performs basic analysis with Pandas and generates a monthly revenue trend chart in the reports folder.

## MySQL analysis

1. Open MySQL Workbench and connect to your local MySQL instance.
2. Open `sql/sales_analysis.sql`.
3. Run the database and table setup statements.
4. Use MySQL Workbench's **Table Data Import Wizard** to import `dataset/sales_data.csv` into the sales table.
5. Run the analysis queries to explore revenue, profit, regions, categories and products.

The SQL file contains the schema setup and example business analysis queries. Update the import column mapping if your local MySQL wizard detects different data types.

## Excel workbook

Open `excel/sales_analysis_workbook.xlsx` to review the raw sales data and prepared summary sheets, including regional, category, product and monthly views.

## Business questions explored

- What are the overall revenue, profit and order metrics?
- Which regions contribute the most revenue?
- Which product categories contribute most to sales?
- Which products are the strongest revenue contributors?
- How does revenue change over time?
- How do the results change when the user filters by region, category, status or date?

## Skills demonstrated

**Data analysis:** data inspection, filtering, grouping, aggregation and KPI calculation.  
**SQL:** database/table setup and analytical queries.  
**Visualization:** trend, comparison and contribution charts.  
**Reporting:** Excel summaries and downloadable filtered CSV data.  
**Dashboarding:** interactive controls and business-focused presentation.

## Future improvements

- Add a Power BI report using the same dataset.
- Add automated data-quality checks and a documented cleaning pipeline.
- Add tests for core calculations and dashboard data transformations.
- Connect the dashboard to a live database or refreshed data source.
- Add a deployment workflow for a public hosted dashboard.

---

## About the developer

<div align="center">

### Vinit Kumar
**Aspiring Data Analyst | B.Tech CSE (AI & ML), 2027**

Maharaja Ranjit Singh Punjab Technical University, Bathinda  
Bathinda, Punjab, India

</div>

I am a B.Tech CSE (AI & ML) student building practical projects in data analytics, business intelligence and data visualization. I enjoy using Python, SQL, Excel and dashboards to turn raw data into clear, useful insights.

### Connect with me

- **Portfolio:** https://vinit-livid.vercel.app/
- **GitHub:** https://github.com/vinitquantix
- **LinkedIn:** https://www.linkedin.com/in/vinit-rajput-644166314/
- **Email:** vinitrajput4143@gmail.com
- **Instagram:** https://www.instagram.com/b_4__badsaah
- **Facebook:** https://www.facebook.com/share/154ELeqoKiK/
- **X (Twitter):** Add profile link when available.

---

<div align="center">

**Designed and developed by Vinit Kumar · VINIT QUANTIX**

</div>
