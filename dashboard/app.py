from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Vinit Quantix | Sales Analytics", page_icon="📊", layout="wide")
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "dataset" / "sales_data.csv"

@st.cache_data
def load_data():
    data = pd.read_csv(DATA, parse_dates=["Order_Date"])
    return data

df = load_data()
st.title("📊 VINIT QUANTIX | Sales Analytics Dashboard")
st.caption("Interactive business intelligence dashboard • Sample synthetic dataset • 2024–2025")
st.sidebar.header("Dashboard Filters")
regions = st.sidebar.multiselect("Region", sorted(df.Region.unique()), default=sorted(df.Region.unique()))
categories = st.sidebar.multiselect("Category", sorted(df.Category.unique()), default=sorted(df.Category.unique()))
statuses = st.sidebar.multiselect("Order status", sorted(df.Order_Status.unique()), default=["Delivered"])
min_date, max_date = df.Order_Date.min().date(), df.Order_Date.max().date()
date_range = st.sidebar.date_input("Order date range", (min_date, max_date), min_value=min_date, max_value=max_date)

filtered = df[df.Region.isin(regions) & df.Category.isin(categories) & df.Order_Status.isin(statuses)].copy()
if isinstance(date_range, tuple) and len(date_range)==2:
    filtered = filtered[filtered.Order_Date.dt.date.between(date_range[0], date_range[1])]
if filtered.empty:
    st.warning("No records match these filters.")
    st.stop()

revenue = filtered.Revenue.sum()
profit = filtered.Profit.sum()
orders = filtered.Order_ID.nunique()
aov = revenue/orders if orders else 0
margin = profit/revenue*100 if revenue else 0
c1,c2,c3,c4,c5 = st.columns(5)
c1.metric("Revenue", f"₹{revenue:,.0f}")
c2.metric("Profit", f"₹{profit:,.0f}")
c3.metric("Orders", f"{orders:,}")
c4.metric("Avg. order value", f"₹{aov:,.0f}")
c5.metric("Profit margin", f"{margin:.1f}%")

left,right = st.columns(2)
monthly = filtered.set_index("Order_Date").resample("MS")[["Revenue","Profit"]].sum().reset_index()
left.subheader("Monthly revenue trend")
left.plotly_chart(px.line(monthly, x="Order_Date", y="Revenue", markers=True), use_container_width=True)
right.subheader("Revenue by region")
region = filtered.groupby("Region",as_index=False).Revenue.sum().sort_values("Revenue",ascending=False)
right.plotly_chart(px.bar(region,x="Region",y="Revenue",color="Region"),use_container_width=True)

left,right = st.columns(2)
left.subheader("Category contribution")
cat = filtered.groupby("Category",as_index=False).Revenue.sum()
left.plotly_chart(px.pie(cat,names="Category",values="Revenue",hole=.45),use_container_width=True)
right.subheader("Top 10 products")
prod = filtered.groupby("Product",as_index=False).Revenue.sum().nlargest(10,"Revenue")
right.plotly_chart(px.bar(prod,x="Revenue",y="Product",orientation="h"),use_container_width=True)

st.subheader("Sales data")
st.dataframe(filtered.sort_values("Order_Date",ascending=False), use_container_width=True, hide_index=True)
st.download_button("⬇️ Download filtered data (CSV)", filtered.to_csv(index=False).encode("utf-8"), "filtered_sales_data.csv", "text/csv")
st.info("Dataset is synthetic and created for learning/demo purposes. Replace it with authorized real business data for production analysis.")


st.divider()
with st.expander("👨‍💻 About the Developer | Contact Me", expanded=False):
    st.markdown("""
    ### Vinit Kumar
    **Data Analyst | B.Tech CSE (AI & ML) — 2027**

    Maharaja Ranjit Singh Punjab Technical University, Bathinda  
    Bathinda, Punjab, India

    **About Me**  
    I am a B.Tech CSE (AI & ML) student interested in Data Analytics, business intelligence,
    data visualization, and building practical projects using Python, SQL, Excel, and dashboards.

    **Skills**  
    Python • SQL • Excel • Pandas • Plotly • Streamlit • Data Visualization
    """)
    st.markdown("**Contact & Social Profiles**")
    st.markdown(
        "- [Email](mailto:vinitrajput4143@gmail.com)\n"
        "- [Portfolio](https://vinit-livid.vercel.app/)\n"
        "- [GitHub](https://github.com/vinitquantix)\n"
        "- [LinkedIn](https://www.linkedin.com/in/vinit-rajput-644166314/)\n"
        "- [Instagram](https://www.instagram.com/b_4__badsaah?hvrq=MWs1djNqN3I2b2oxOA==)\n"
        "- [Facebook](https://www.facebook.com/share/154ELeqoKiK/)\n"
        "- **X (Twitter):** Handle/link not yet provided"
    )
