# 📊 Executive Sales BI Dashboard

> **Google Business Intelligence Professional Certificate Project**

An end-to-end Business Intelligence solution featuring ETL pipeline, data warehouse modeling, and interactive executive dashboards for sales performance tracking.

## 🎯 Features

- **ETL Pipeline**: Automated data extraction, transformation, and loading
- **Star Schema Data Model**: Dimensional modeling for efficient analytics
- **Interactive Dashboard**: Real-time KPIs, trends, and drill-down capabilities
- **Automated Reporting**: Scheduled email reports with key insights
- **Forecasting**: Time-series predictions for sales projections

## 🛠️ Tech Stack

- **Python 3.10+** - ETL scripts
- **SQL** - Data warehouse queries
- **Google BigQuery** - Cloud data warehouse
- **Looker Studio / Tableau** - Visualization
- **Pandas** - Data processing

## 📁 Project Structure

```
sales-bi-dashboard/
├── etl/
│   ├── extract.py          # Data extraction scripts
│   ├── transform.py         # Data transformations
│   └── load.py              # Load to data warehouse
├── models/
│   ├── dim_customer.sql     # Customer dimension
│   ├── dim_product.sql      # Product dimension
│   ├── dim_date.sql         # Date dimension
│   ├── dim_region.sql       # Region dimension
│   └── fact_sales.sql       # Sales fact table
├── analysis/
│   ├── kpi_queries.sql      # KPI calculations
│   ├── trends.sql           # Trend analysis
│   └── forecasting.py       # Sales forecasting
├── dashboard/
│   ├── dashboard_config.json # Dashboard configuration
│   └── screenshots/          # Dashboard screenshots
├── data/
│   └── sample_data.csv      # Sample sales data
├── reports/
│   └── weekly_report.py     # Automated reporting
├── requirements.txt
└── README.md
```

## 📊 Data Model (Star Schema)

```
                    ┌─────────────────┐
                    │   dim_date      │
                    │─────────────────│
                    │ date_key (PK)   │
                    │ date            │
                    │ day_of_week     │
                    │ month           │
                    │ quarter         │
                    │ year            │
                    └────────┬────────┘
                             │
┌─────────────────┐          │          ┌─────────────────┐
│  dim_customer   │          │          │   dim_product   │
│─────────────────│          │          │─────────────────│
│ customer_key(PK)│          │          │ product_key(PK) │
│ customer_id     │          │          │ product_id      │
│ customer_name   │          │          │ product_name    │
│ segment         │          │          │ category        │
│ region_key (FK) │          │          │ subcategory     │
└────────┬────────┘          │          │ brand           │
         │                   │          └────────┬────────┘
         │          ┌────────┴────────┐          │
         └──────────┤   fact_sales    ├──────────┘
                    │─────────────────│
                    │ sales_key (PK)  │
                    │ date_key (FK)   │
                    │ customer_key(FK)│
                    │ product_key(FK) │
                    │ region_key (FK) │
                    │ quantity        │
                    │ unit_price      │
                    │ discount        │
                    │ total_revenue   │
                    │ profit          │
                    └────────┬────────┘
                             │
                    ┌────────┴────────┐
                    │   dim_region    │
                    │─────────────────│
                    │ region_key (PK) │
                    │ region_name     │
                    │ country         │
                    │ state           │
                    │ city            │
                    └─────────────────┘
```

## 📈 Key KPIs

| KPI | Description | Target |
|-----|-------------|--------|
| Total Revenue | Sum of all sales | Growth YoY |
| Profit Margin | (Revenue - Cost) / Revenue | > 20% |
| Customer Acquisition | New customers per period | +10% MoM |
| Average Order Value | Revenue / Number of Orders | > $500 |
| Sales by Region | Revenue breakdown by geography | Balanced |
| Top Products | Best-selling products by revenue | Top 10 tracked |

## 🚀 Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run ETL pipeline
python etl/extract.py
python etl/transform.py
python etl/load.py

# Generate sample data
python data/generate_sample.py

# Run weekly report
python reports/weekly_report.py
```

## 💡 Key Concepts Demonstrated

1. **ETL Pipeline Design**: Extract-Transform-Load workflows
2. **Dimensional Modeling**: Star schema for analytics
3. **SQL Analytics**: Complex aggregations and window functions
4. **KPI Development**: Defining and tracking business metrics
5. **Dashboard Design**: Effective data visualization
6. **Data Storytelling**: Communicating insights effectively

## 📝 License

MIT License - Abdallah Seyam
