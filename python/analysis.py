from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "dataset" / "sales_data.csv", parse_dates=["Order_Date"])
delivered = df[df["Order_Status"] == "Delivered"].copy()

print("ROWS:", len(df))
print("\\nOVERALL KPIs")
print(delivered[["Revenue","Profit","Quantity"]].sum())
print("\\nREGION PERFORMANCE")
print(delivered.groupby("Region")[["Revenue","Profit"]].sum().sort_values("Revenue", ascending=False))
print("\\nTOP PRODUCTS")
print(delivered.groupby("Product")["Revenue"].sum().sort_values(ascending=False).head(10))

monthly = delivered.set_index("Order_Date").resample("MS")[["Revenue","Profit"]].sum()
monthly.plot(figsize=(11,5), marker="o", title="Monthly Revenue & Profit")
plt.ylabel("Amount")
plt.tight_layout()
out = ROOT / "reports" / "monthly_trend.png"
plt.savefig(out, dpi=160)
print(f"\\nChart saved to: {out}")
