# 📊 Option 2 – Demand Forecasting & Customer Analytics
**PR United Manufacturing Co. | Data Analyst Assessment**

## Overview

This project delivers a complete data-driven solution for **Demand Forecasting & Customer Analytics** using the Global Superstore dataset (2011–2014). It covers all five required components:

1. ✅ Next Month Product Demand Prediction
2. ✅ Seasonal Trend Analysis
3. ✅ Customer Segmentation (RFM)
4. ✅ Purchase Behaviour Analysis
5. ✅ Customer Lifetime Value (CLV)

## Dataset

- **Source:** Global Superstore Dataset
- **Rows:** 51,290 transactions
- **Customers:** 4,873 unique customers
- **Period:** January 2011 – December 2014
- **Markets:** US, EU, APAC, LATAM, EMEA, Africa, Canada

## Project Structure

```
Option2_Demand_Forecasting/
├── analysis.py              # Main Python analysis script
├── dashboard.html           # Interactive HTML dashboard
├── Report.md                # Full written report with findings
├── README.md                # This file
├── rfm_segments.csv         # Output: RFM segmentation results
├── demand_forecast.csv      # Output: Jan 2015 demand forecast
├── clv_analysis.csv         # Output: CLV per customer
└── charts.png               # Output: All 6 analysis charts
```

## How to Run

### Requirements
```bash
pip install pandas numpy matplotlib
```

### Run the Analysis
```bash
# Place Global_Superstore_Dataset.csv in the same folder
python analysis.py
```

This generates:
- `charts.png` — 6-panel analysis chart
- `rfm_segments.csv` — RFM scores and segments for all customers
- `demand_forecast.csv` — January 2015 demand forecast by sub-category
- `clv_analysis.csv` — CLV and segment for each customer

### View the Dashboard
Open `dashboard.html` in any modern browser. No server needed — it runs fully offline.

## Key Findings

| Finding | Value |
|---|---|
| Revenue Growth (4 years) | +90% ($2.26M → $4.30M) |
| Jan 2015 Forecast | 5,778 units |
| Peak Season | Autumn (33% of annual revenue) |
| Champion Customers | 28.4% of base, avg $4,999 spend |
| Loss-making Orders | 22% of all orders (discount > 20%) |
| Tables Sub-Category | –8.5% margin (only negative sub-cat) |
| Avg Customer CLV | $2,594 |

## Methodology

| Component | Approach |
|---|---|
| Demand Forecasting | Linear regression per sub-category (48-month history) |
| Seasonal Analysis | Month/season groupby aggregation |
| Customer Segmentation | RFM scoring with quartile binning → 5 segments |
| Purchase Behaviour | Grouped analysis by RFM segment + discount impact |
| CLV | Avg Order Value × Purchase Frequency × Lifespan |

## Tools Used

- **Python** — Pandas, NumPy, Matplotlib
- **HTML/CSS/JavaScript** — Chart.js (interactive dashboard)
- **SQL-compatible logic** — groupby, aggregation, window-like scoring

## Submission

- **Candidate:** Abhishek Prasad
- **Email:** prasadabhishek903.ap@gmail.com
- **Deadline:** Wednesday, 8:00 AM IST
