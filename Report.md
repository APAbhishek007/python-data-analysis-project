# Option 2 – Demand Forecasting & Customer Analytics
**PR United Manufacturing Co. | Data Analyst Assessment**
**Dataset:** Global Superstore (2011–2014) | 51,290 transactions | 4,873 customers

---

## Executive Summary

This report presents a complete data-driven solution for demand forecasting, seasonal trend analysis, customer segmentation, purchase behaviour analysis, and Customer Lifetime Value (CLV) modelling using the Global Superstore dataset. The analysis spans four years (2011–2014) across 7 global markets, 3 product categories, 17 sub-categories and 4,873 unique customers.

**Key Findings at a Glance:**
- Total revenue grew from **$2.26M (2011)** to **$4.30M (2014)** — a **90% increase** over 4 years.
- **Autumn (Sep–Nov)** is the highest-demand season — accounting for ~33% of annual revenue.
- **28.4% of customers are Champions** — generating an average of $4,999 each.
- **Tables sub-category** has a **negative profit margin (–8.5%)** and should be reviewed.
- Discounts above 20% consistently **destroy profitability** — avg loss of $56 per order.
- Predicted demand for **January 2015: 5,778 units** (up from 5,052 avg in 2014).

---

## 1. Next Month Product Demand Prediction

### Methodology
A **linear regression model** was applied per sub-category using 48 months of historical data (Jan 2011 – Dec 2014). Each sub-category was modelled independently with time encoded as a monotone integer (month index). The resulting trend line was extrapolated to January 2015 (t = 49).

### Results

| Sub-Category | Forecast (Jan 2015) | Trend |
|---|---|---|
| Binders | 710 units | ↑ Strong growth |
| Storage | 541 units | ↑ Steady growth |
| Art | 520 units | ↑ Steady growth |
| Paper | 408 units | ↑ Moderate |
| Chairs | 393 units | ↑ Moderate |
| Phones | 371 units | ↑ Moderate |
| Furnishings | 362 units | → Stable |
| Accessories | 361 units | ↑ Moderate |
| Labels | 307 units | ↑ Moderate |
| Supplies | 287 units | → Stable |
| Fasteners | 277 units | → Stable |
| Bookcases | 275 units | → Stable |
| Envelopes | 267 units | → Stable |
| Copiers | 253 units | ↑ Moderate |
| Appliances | 194 units | → Stable |
| Machines | 155 units | → Stable |
| Tables | 97 units | ↓ Declining |

**Total Forecast for Jan 2015: 5,778 units**

### Insights
- Binders, Storage, and Art are the **top 3 highest-demand** sub-categories — procurement teams should prioritise these.
- The YoY upward trend is consistent: demand grew ~13% year-over-year from 2011–2014.
- Tables is the only declining sub-category — consistent with its negative profit margin.

---

## 2. Seasonal Trend Analysis

### Revenue by Season (All Years)

| Season | Total Revenue | Share |
|---|---|---|
| Autumn (Sep–Nov) | $4,156,971 | 32.9% |
| Summer (Jun–Aug) | $3,313,026 | 26.2% |
| Winter (Dec–Feb) | $2,799,725 | 22.1% |
| Spring (Mar–May) | $2,373,183 | 18.8% |

### Top Revenue Months
1. **December** – $1,580,816 (Holiday/Year-end procurement)
2. **November** – $1,551,319 (Pre-holiday inventory buildup)
3. **September** – $1,437,432 (Back-to-office, new fiscal quarters)
4. **August** – $1,293,852 (Back-to-school, summer ordering)
5. **June** – $1,269,751 (Mid-year purchasing)

### Seasonal Peaks per Category
- **ALL 17 sub-categories** peak in Autumn (Sep–Nov) — reflecting corporate budget cycles and year-end purchasing.
- December and November individually dominate, suggesting a strong Q4 push across all product lines.
- Spring (Mar–May) is the weakest season — inventory levels and promotions should be adjusted accordingly.

### Business Implications
- **Stock up in August–September** to fulfil Autumn demand surge.
- Run **promotions in Spring** (Mar–May) to compensate for the seasonal dip.
- Capacity planning for shipping and fulfilment should prioritise **Q4**.

---

## 3. Customer Segmentation (RFM Analysis)

### Methodology
RFM (Recency, Frequency, Monetary) scoring was applied to all 4,873 customers. Each dimension was scored 1–4 using quartile binning; combined scores were mapped to 5 segments.

### Segment Definitions
- **Champions (10–12):** Bought recently, buy often, spend the most.
- **Loyal Customers (8–9):** Regular buyers, good spenders.
- **Potential Loyalists (6–7):** Recent customers with growing frequency.
- **At Risk (4–5):** Formerly active customers who haven't returned.
- **Lost Customers (3):** Inactive, low value.

### Results

| Segment | Customers | % Share | Avg Recency (days) | Avg Frequency | Avg Spend ($) |
|---|---|---|---|---|---|
| Champions | 1,385 | 28.4% | 52.8 | 8.4 orders | $4,999 |
| Loyal Customers | 1,163 | 23.9% | 118.3 | 6.0 orders | $2,873 |
| Potential Loyalists | 997 | 20.5% | 183.1 | 4.1 orders | $1,595 |
| At Risk | 858 | 17.6% | 331.8 | 2.7 orders | $781 |
| Lost Customers | 470 | 9.6% | 707.9 | 1.6 orders | $250 |

### Recommended Actions per Segment
| Segment | Strategy |
|---|---|
| Champions | Loyalty rewards, early product access, referral program |
| Loyal Customers | Upsell to premium products, membership perks |
| Potential Loyalists | Personalised recommendations, engagement campaigns |
| At Risk | Win-back emails, special discounts, direct outreach |
| Lost Customers | Low-cost reactivation email, survey to understand churn |

---

## 4. Purchase Behaviour Analysis

### Behaviour by RFM Segment

| Segment | Avg Order Value | Avg Discount | Preferred Ship Mode |
|---|---|---|---|
| Champions | $288.87 | 14% | Standard Class |
| Loyal Customers | $246.36 | 14% | Standard Class |
| Potential Loyalists | $198.92 | 15% | Standard Class |
| At Risk | $149.51 | 16% | Standard Class |
| Lost Customers | $91.60 | 18% | Standard Class |

**Key observations:**
- All segments prefer **Office Supplies** as their primary category.
- **Standard Class shipping** is universally preferred — investing in speed improvements may have limited impact.
- Higher-value segments (Champions, Loyal) use **less discount** — confirming they buy on value, not price.
- Lost Customers receive the **highest discounts (18%)** yet have the lowest spend — discounts are not retaining them.

### Discount Impact on Profitability

| Discount Tier | Avg Profit per Order | # Orders |
|---|---|---|
| 0% | $61.04 | 29,009 |
| 1–10% | $72.28 | 4,679 |
| 11–20% | $27.61 | 6,274 |
| 21–50% | **–$56.19** | 7,156 |
| >50% | **–$98.89** | 4,172 |

**Critical finding:** Discounts above 20% result in **losses on every order**. 11,328 orders (22% of total) are actively losing money due to high discounting. This represents a major opportunity for margin improvement.

---

## 5. Customer Lifetime Value (CLV)

### Methodology
CLV was calculated using the formula:

```
CLV = Avg Order Value × Purchase Frequency × Customer Lifespan (years)
```

### Distribution Summary

| Metric | Value |
|---|---|
| Average CLV | $2,594 |
| Median CLV | $1,894 |
| Top 25% CLV | $3,763+ |
| Max CLV | $25,042 |

### Top 10 Customers by CLV

| Customer ID | Total Sales | Orders | CLV |
|---|---|---|---|
| SM-203204 | $25,042 | 5 | $25,042 |
| TC-209804 | $19,050 | 5 | $19,050 |
| CS-118451 | $16,655 | 11 | $16,655 |
| SP-209202 | $16,566 | 12 | $16,566 |
| VG-218051 | $15,654 | 7 | $15,654 |
| RB-193604 | $15,117 | 6 | $15,117 |
| PF-191201 | $15,063 | 8 | $15,063 |
| TA-213854 | $14,596 | 4 | $14,596 |
| BF-110051 | $14,563 | 9 | $14,563 |
| AB-101054 | $14,476 | 10 | $14,476 |

### CLV by Segment

| Segment | Avg CLV |
|---|---|
| Champions | $4,999.57 |
| Loyal Customers | $2,872.69 |
| Potential Loyalists | $1,594.73 |
| At Risk | $781.01 |
| Lost Customers | $250.04 |

**CLV Insight:** Champions have a CLV **20× higher** than Lost Customers. A 5% improvement in Champion retention translates to approximately **$346,000** in additional lifetime revenue.

---

## 6. Strategic Recommendations

1. **Reduce discount depth** — Cap discounts at 20% to eliminate loss-making orders. Re-evaluate 22% of current orders.
2. **Focus inventory on Binders, Storage, Art** — These are the highest-demand sub-categories for Jan 2015.
3. **Seasonal planning** — Front-load inventory procurement in August for Autumn peak; launch spring promotions (Mar–May) to lift the weakest season.
4. **Discontinue or reprice Tables** — The only sub-category with a negative margin (–8.5%) representing $64K in losses.
5. **Prioritise Champion retention** — Champions represent 28.4% of customers but drive disproportionate revenue. Invest in VIP loyalty programmes.
6. **Win-back At Risk customers** — 858 customers averaging $781 each represent ~$670K in recoverable revenue.
7. **Explore APAC & EU markets** — These are the top 2 markets by revenue ($3.5M and $2.9M); Canada has the highest margin (26.6%) and room to grow.

---

## Tools & Methodology

| Component | Tool Used |
|---|---|
| Data Cleaning & Analysis | Python (Pandas, NumPy) |
| Demand Forecasting | Linear Regression (NumPy polyfit) |
| Customer Segmentation | RFM Scoring (Quartile Binning) |
| CLV Model | Avg Order Value × Frequency × Lifespan |
| Visualisation | Matplotlib |
| Dashboard | HTML / CSS / JavaScript (Chart.js) |

---

*Submitted by: Abhishek Prasad | prasadabhishek903.ap@gmail.com*
*Dataset: Global Superstore 2011–2014 | 51,290 rows | 4,873 customers*
