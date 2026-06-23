"""
==============================================================
 Option 2 – Demand Forecasting & Customer Analytics
 PR United Manufacturing Co. – Data Analyst Assessment
 Dataset : Global_Superstore_Dataset.csv
==============================================================
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import warnings
warnings.filterwarnings('ignore')

# ── Load & clean ──────────────────────────────────────────────────────────────
df = pd.read_csv('Global_Superstore_Dataset.csv', encoding='latin1')
df['Order.Date'] = pd.to_datetime(df['Order.Date'])
df['Ship.Date']  = pd.to_datetime(df['Ship.Date'])
df['Month']      = df['Order.Date'].dt.month
df['MonthName']  = df['Order.Date'].dt.strftime('%b')
df['YearMonth']  = df['Order.Date'].dt.to_period('M')

print(f"Dataset loaded: {df.shape[0]:,} rows, {df.shape[1]} columns")
print(f"Date range : {df['Order.Date'].min().date()} → {df['Order.Date'].max().date()}")
print(f"Customers  : {df['Customer.ID'].nunique():,}")
print(f"Products   : {df['Product.Name'].nunique():,}")

# ──────────────────────────────────────────────────────────────────────────────
# 1. NEXT MONTH PRODUCT DEMAND PREDICTION
# ──────────────────────────────────────────────────────────────────────────────
print("\n\n══════════════════════════════════════════════")
print("  1. NEXT MONTH DEMAND PREDICTION")
print("══════════════════════════════════════════════")

monthly_qty = (df.groupby(['Year', 'Month'])['Quantity']
               .sum()
               .reset_index()
               .sort_values(['Year','Month']))

# Linear regression per sub-category for Jan 2015 forecast
subcat_monthly = (df.groupby(['Year','Month','Sub.Category'])['Quantity']
                  .sum().reset_index())

forecasts = {}
for sc in df['Sub.Category'].unique():
    sub = subcat_monthly[subcat_monthly['Sub.Category'] == sc].copy()
    sub['t'] = (sub['Year'] - 2011) * 12 + sub['Month']
    coef = np.polyfit(sub['t'], sub['Quantity'], 1)
    t_next = (2015 - 2011) * 12 + 1          # January 2015 = t=49
    forecasts[sc] = max(0, round(coef[0] * t_next + coef[1]))

forecast_df = pd.DataFrame(list(forecasts.items()),
                           columns=['Sub.Category','Forecast_Qty_Jan2015'])
forecast_df = forecast_df.sort_values('Forecast_Qty_Jan2015', ascending=False)
print("\nPredicted demand for January 2015:")
print(forecast_df.to_string(index=False))

# Overall totals
total_2014 = monthly_qty[monthly_qty['Year'] == 2014]['Quantity'].mean()
print(f"\nAvg monthly demand in 2014 : {total_2014:.0f} units")
print(f"Forecast for Jan 2015      : {forecast_df['Forecast_Qty_Jan2015'].sum():,} units")

# ──────────────────────────────────────────────────────────────────────────────
# 2. SEASONAL FASHION TREND ANALYSIS
# ──────────────────────────────────────────────────────────────────────────────
print("\n\n══════════════════════════════════════════════")
print("  2. SEASONAL TREND ANALYSIS")
print("══════════════════════════════════════════════")

season_map = {12:'Winter', 1:'Winter', 2:'Winter',
              3:'Spring', 4:'Spring', 5:'Spring',
              6:'Summer', 7:'Summer', 8:'Summer',
              9:'Autumn', 10:'Autumn', 11:'Autumn'}

df['Season'] = df['Month'].map(season_map)

seasonal = (df.groupby(['Season','Sub.Category'])
            .agg(Total_Qty=('Quantity','sum'), Total_Sales=('Sales','sum'))
            .reset_index())

season_totals = df.groupby('Season')['Sales'].sum().sort_values(ascending=False)
print("\nRevenue by Season:")
for s, v in season_totals.items():
    print(f"  {s:<8}: ${v:>12,.0f}")

peak_monthly = (df.groupby('Month')
                .agg(Qty=('Quantity','sum'), Sales=('Sales','sum'))
                .reset_index())
peak_monthly['MonthName'] = pd.to_datetime(peak_monthly['Month'],
                                            format='%m').dt.strftime('%b')
print("\nPeak months (by revenue):")
print(peak_monthly.sort_values('Sales', ascending=False).head(5)
      [['MonthName','Sales','Qty']].to_string(index=False))

print("\nSeasonal peak per sub-category:")
peak_season = (df.groupby(['Sub.Category','Season'])['Quantity'].sum()
               .reset_index()
               .loc[lambda x: x.groupby('Sub.Category')['Quantity']
                    .transform('max') == x['Quantity']])
print(peak_season[['Sub.Category','Season','Quantity']].to_string(index=False))

# ──────────────────────────────────────────────────────────────────────────────
# 3. CUSTOMER SEGMENTATION  (RFM)
# ──────────────────────────────────────────────────────────────────────────────
print("\n\n══════════════════════════════════════════════")
print("  3. CUSTOMER SEGMENTATION (RFM)")
print("══════════════════════════════════════════════")

snapshot = df['Order.Date'].max() + pd.Timedelta(days=1)

rfm = df.groupby('Customer.ID').agg(
    Recency   = ('Order.Date', lambda x: (snapshot - x.max()).days),
    Frequency = ('Order.ID',   'nunique'),
    Monetary  = ('Sales',      'sum')
).reset_index()

for col in ['Frequency', 'Monetary']:
    rfm[f'{col}_Score'] = pd.qcut(rfm[col].rank(method='first'),
                                   4, labels=[1,2,3,4]).astype(int)
rfm['Recency_Score'] = pd.qcut(rfm['Recency'], 4, labels=[4,3,2,1]).astype(int)
rfm['RFM_Score']     = rfm['Recency_Score'] + rfm['Frequency_Score'] + rfm['Monetary_Score']

def segment_customer(score):
    if score >= 10: return 'Champions'
    elif score >= 8: return 'Loyal Customers'
    elif score >= 6: return 'Potential Loyalists'
    elif score >= 4: return 'At Risk'
    else:            return 'Lost Customers'

rfm['Segment'] = rfm['RFM_Score'].apply(segment_customer)

seg_summary = (rfm.groupby('Segment')
               .agg(Customer_Count = ('Customer.ID','count'),
                    Avg_Recency    = ('Recency','mean'),
                    Avg_Frequency  = ('Frequency','mean'),
                    Avg_Monetary   = ('Monetary','mean'))
               .round(1))
print("\nRFM Segment Summary:")
print(seg_summary.to_string())

pct = (rfm['Segment'].value_counts(normalize=True) * 100).round(1)
print("\nSegment distribution (%):")
print(pct.to_string())

# ──────────────────────────────────────────────────────────────────────────────
# 4. PURCHASE BEHAVIOR ANALYSIS
# ──────────────────────────────────────────────────────────────────────────────
print("\n\n══════════════════════════════════════════════")
print("  4. PURCHASE BEHAVIOR ANALYSIS")
print("══════════════════════════════════════════════")

rfm_seg = rfm[['Customer.ID','Segment']].rename(columns={'Segment':'RFM_Segment'})
df_seg  = df.merge(rfm_seg, on='Customer.ID', how='left')

behavior = (df_seg.groupby('RFM_Segment')
            .agg(Avg_Order_Value    = ('Sales',    'mean'),
                 Avg_Discount       = ('Discount', 'mean'),
                 Preferred_Category = ('Category', lambda x: x.mode()[0]),
                 Avg_Shipping_Cost  = ('Shipping.Cost', 'mean'),
                 Preferred_Ship     = ('Ship.Mode', lambda x: x.mode()[0]))
            .round(2))
print("\nPurchase Behavior by RFM Segment:")
print(behavior.to_string())

# Discount impact on profit
df['Disc_Bucket'] = pd.cut(df['Discount'],
                            bins=[-0.01,0,0.10,0.20,0.50,1.0],
                            labels=['0%','1-10%','11-20%','21-50%','>50%'])
disc_impact = (df.groupby('Disc_Bucket', observed=True)
               .agg(Avg_Profit=('Profit','mean'), Orders=('Order.ID','count'))
               .round(2))
print("\nDiscount Bucket → Avg Profit:")
print(disc_impact.to_string())

# ──────────────────────────────────────────────────────────────────────────────
# 5. CUSTOMER LIFETIME VALUE (CLV)
# ──────────────────────────────────────────────────────────────────────────────
print("\n\n══════════════════════════════════════════════")
print("  5. CUSTOMER LIFETIME VALUE (CLV)")
print("══════════════════════════════════════════════")

clv = df.groupby('Customer.ID').agg(
    Total_Sales  = ('Sales',      'sum'),
    Total_Profit = ('Profit',     'sum'),
    Total_Orders = ('Order.ID',   'nunique'),
    First_Order  = ('Order.Date', 'min'),
    Last_Order   = ('Order.Date', 'max')
).reset_index()

clv['Lifespan_Years'] = ((clv['Last_Order'] - clv['First_Order']).dt.days / 365).clip(lower=0.08)
clv['Avg_Order_Value'] = clv['Total_Sales'] / clv['Total_Orders']
clv['Purchase_Freq']   = clv['Total_Orders'] / clv['Lifespan_Years']

# CLV = Avg Order Value × Purchase Frequency × Lifespan
clv['CLV'] = (clv['Avg_Order_Value'] * clv['Purchase_Freq'] * clv['Lifespan_Years']).round(2)

print("\nCLV Distribution:")
print(clv['CLV'].describe().round(2))

print("\nTop 10 Customers by CLV:")
top10 = clv.nlargest(10, 'CLV')[
    ['Customer.ID','Total_Sales','Total_Orders','Lifespan_Years','CLV']].round(2)
print(top10.to_string(index=False))

print("\nCLV by RFM Segment:")
clv_seg = clv.merge(rfm[['Customer.ID','Segment']], on='Customer.ID')
print(clv_seg.groupby('Segment')['CLV'].mean().sort_values(ascending=False).round(2).to_string())

# ──────────────────────────────────────────────────────────────────────────────
# 6. CHARTS
# ──────────────────────────────────────────────────────────────────────────────
colors = ['#2563EB','#10B981','#F59E0B','#EF4444','#8B5CF6']

fig, axes = plt.subplots(3, 2, figsize=(16, 18))
fig.suptitle('Option 2 – Demand Forecasting & Customer Analytics\nGlobal Superstore | 2011–2014',
             fontsize=16, fontweight='bold', y=0.98)

# Plot 1 – Demand Forecast
ax = axes[0,0]
top_fc = forecast_df.head(8)
bars = ax.barh(top_fc['Sub.Category'], top_fc['Forecast_Qty_Jan2015'], color=colors[0])
ax.set_title('Forecasted Demand – Jan 2015 (Top 8)', fontweight='bold')
ax.set_xlabel('Predicted Units')
for bar in bars:
    ax.text(bar.get_width()+5, bar.get_y()+bar.get_height()/2,
            f"{int(bar.get_width()):,}", va='center', fontsize=9)

# Plot 2 – Monthly Seasonal Revenue
ax = axes[0,1]
months_order = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
monthly_rev = df.groupby('Month')['Sales'].sum().reset_index()
monthly_rev['MonthName'] = pd.to_datetime(monthly_rev['Month'], format='%m').dt.strftime('%b')
monthly_rev = monthly_rev.set_index('MonthName').reindex(months_order)
ax.bar(range(12), monthly_rev['Sales'], color=colors[1])
ax.set_xticks(range(12))
ax.set_xticklabels(months_order)
ax.set_title('Monthly Revenue Trend (All Years)', fontweight='bold')
ax.set_ylabel('Total Revenue ($)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x/1e6:.1f}M'))

# Plot 3 – RFM Segments
ax = axes[1,0]
seg_counts = rfm['Segment'].value_counts()
wedge_colors = ['#2563EB','#10B981','#F59E0B','#EF4444','#8B5CF6']
ax.pie(seg_counts.values, labels=seg_counts.index,
       autopct='%1.1f%%', colors=wedge_colors, startangle=140)
ax.set_title('Customer Segmentation (RFM)', fontweight='bold')

# Plot 4 – CLV by Segment
ax = axes[1,1]
clv_by_seg = clv_seg.groupby('Segment')['CLV'].mean().sort_values(ascending=False)
ax.bar(clv_by_seg.index, clv_by_seg.values, color=colors)
ax.set_title('Avg CLV by Customer Segment', fontweight='bold')
ax.set_ylabel('Avg CLV ($)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
ax.tick_params(axis='x', rotation=20)

# Plot 5 – Seasonal Quantity by Sub-Category (heatmap-style)
ax = axes[2,0]
season_pivot = df.groupby(['Season','Sub.Category'])['Quantity'].sum().unstack('Season')
season_pivot = season_pivot[['Winter','Spring','Summer','Autumn']]
im = ax.imshow(season_pivot.values, aspect='auto', cmap='YlOrRd')
ax.set_xticks(range(4))
ax.set_xticklabels(season_pivot.columns)
ax.set_yticks(range(len(season_pivot.index)))
ax.set_yticklabels(season_pivot.index, fontsize=8)
ax.set_title('Seasonal Demand Heatmap by Sub-Category', fontweight='bold')
plt.colorbar(im, ax=ax)

# Plot 6 – Discount vs Avg Profit
ax = axes[2,1]
disc_vals = disc_impact.reset_index()
bar_colors = [colors[1] if v >= 0 else colors[3] for v in disc_vals['Avg_Profit']]
ax.bar(disc_vals['Disc_Bucket'].astype(str), disc_vals['Avg_Profit'], color=bar_colors)
ax.axhline(0, color='black', linewidth=0.8, linestyle='--')
ax.set_title('Discount Rate vs Avg Profit per Order', fontweight='bold')
ax.set_xlabel('Discount Bucket')
ax.set_ylabel('Avg Profit ($)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig('charts.png', dpi=150, bbox_inches='tight')
print("\n✅  charts.png saved.")

# ── Save processed CSVs ───────────────────────────────────────────────────────
rfm.to_csv('rfm_segments.csv', index=False)
forecast_df.to_csv('demand_forecast.csv', index=False)
clv.merge(rfm[['Customer.ID','Segment']], on='Customer.ID').to_csv('clv_analysis.csv', index=False)

print("\n✅  rfm_segments.csv, demand_forecast.csv, clv_analysis.csv saved.")
print("\n✅  Analysis complete!")
