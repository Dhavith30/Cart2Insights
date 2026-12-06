import streamlit as st
import plotly.express as px
from database import get_engine
from queries import (
    KPI_QUERY,
    TOTAL_SELLERS_QUERY,
    MONTHLY_REVENUE_QUERY,
    TOP_CATEGORIES_QUERY,
    STATE_SALES_QUERY,
    CUSTOMER_TYPE_QUERY,
    TOP_CUSTOMERS_QUERY,
    TOP_SELLERS_QUERY,
    DELIVERY_STATUS_QUERY,
    REVIEW_DIST_QUERY,
)
from utils import run_query, format_currency

st.set_page_config(page_title="Cart2Insights Dashboard", layout="wide")
st.title("Cart2Insights: Decoding E-Commerce Performance")

engine = get_engine()

section = st.sidebar.radio(
    "Select Analysis Section",
    [
        "1. Business Overview",
        "2. Sales Analysis",
        "3. Customer Analysis",
        "4. Seller & Product Analysis",
        "5. Delivery Analysis",
        "6. Customer Experience",
    ],
)

if section == "1. Business Overview":
    st.header("Business Overview")
    kpi_df = run_query(KPI_QUERY, engine)
    seller_df = run_query(TOTAL_SELLERS_QUERY, engine)

    col1, col2, col3, col4, col5, col6 = st.columns(6)
    col1.metric("Total Revenue", format_currency(kpi_df["total_revenue"].iloc[0]))
    col2.metric("Total Orders", f"{int(kpi_df['total_orders'].iloc[0]):,}")
    col3.metric("Total Customers", f"{int(kpi_df['total_customers'].iloc[0]):,}")
    col4.metric("Total Sellers", f"{int(seller_df['total_sellers'].iloc[0]):,}")
    col5.metric("Avg Order Value", f"${kpi_df['avg_order_value'].iloc[0]:.2f}")
    col6.metric("Avg Review Score", f"{kpi_df['avg_review_score'].iloc[0]:.2f} / 5")

    st.subheader("Key Business Insights")
    st.markdown("""
    * The platform has achieved a strong overall revenue volume with nearly 100,000 total orders processed.
    * Average Order Value remains healthy, showing that customers regularly purchase mid-to-high value items rather than just low-cost goods.
    * Comparing the total customer base against active sellers indicates high buyer demand and room to onboard more sellers.
    * With an average review score above 4.0, overall customer satisfaction across the platform is positive.
    * Overall business metrics reflect steady marketplace adoption and strong operational scale.
    """)

elif section == "2. Sales Analysis":
    st.header("Sales & Revenue Analysis")
    monthly_df = run_query(MONTHLY_REVENUE_QUERY, engine)
    fig_trend = px.line(monthly_df, x="month", y="revenue", markers=True, title="Monthly Revenue Trend")
    st.plotly_chart(fig_trend, use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        cat_df = run_query(TOP_CATEGORIES_QUERY, engine)
        fig_cat = px.bar(cat_df, x="revenue", y="category", orientation="h", title="Top 10 Product Categories")
        st.plotly_chart(fig_cat, use_container_width=True)
    with col2:
        state_df = run_query(STATE_SALES_QUERY, engine)
        fig_state = px.bar(state_df, x="state", y="revenue", title="Top 10 States by Revenue")
        st.plotly_chart(fig_state, use_container_width=True)

    st.subheader("Key Business Insights")
    st.markdown("""
    * Monthly revenue shows strong seasonal spikes, especially during major promotional periods like November.
    * Top categories such as health_beauty, watches_gifts, and bed_bath_table contribute a major share of total platform revenue.
    * Sales are heavily concentrated in a few major states like SP, RJ, and MG rather than being evenly distributed.
    * Expanding targeted marketing campaigns into smaller, emerging states can unlock new revenue streams.
    * Maintaining steady inventory levels in the top 10 categories is critical to preventing monthly revenue dips.
    """)

elif section == "3. Customer Analysis":
    st.header("Customer Behavior & Segmentation")
    cust_type_df = run_query(CUSTOMER_TYPE_QUERY, engine)
    col1, col2 = st.columns(2)
    with col1:
        fig_pie = px.pie(cust_type_df, names="customer_type", values="customer_count", title="New vs Repeat Customers")
        st.plotly_chart(fig_pie, use_container_width=True)
    with col2:
        st.subheader("Top 10 Customers by Spending")
        top_cust_df = run_query(TOP_CUSTOMERS_QUERY, engine)
        st.dataframe(top_cust_df, use_container_width=True)

    st.subheader("Key Business Insights")
    st.markdown("""
    * Over 95% of the customer base consists of one-time buyers, highlighting a major opportunity to improve retention.
    * Repeat customer volume is very low, making post-purchase engagement a top business priority.
    * The top 10 high-spending customers generate significant value and should be rewarded with VIP loyalty benefits.
    * Offering next-order discount coupons immediately after delivery can convert one-time shoppers into repeat buyers.
    * Segmenting buyers by order frequency and spending helps tailor personalized email and app promotions.
    """)

elif section == "4. Seller & Product Analysis":
    st.header("Seller & Product Performance")
    col1, col2 = st.columns(2)
    with col1:
        top_sellers_df = run_query(TOP_SELLERS_QUERY, engine)
        fig_sellers = px.bar(top_sellers_df, x="revenue", y="seller_id", orientation="h", title="Top 10 Sellers by Revenue")
        st.plotly_chart(fig_sellers, use_container_width=True)
    with col2:
        cat_df = run_query(TOP_CATEGORIES_QUERY, engine)
        st.subheader("Category Performance Table")
        st.dataframe(cat_df, use_container_width=True)

    st.subheader("Key Business Insights")
    st.markdown("""
    * A small group of top-performing sellers captures a disproportionately large share of total marketplace revenue.
    * Many smaller sellers have low order volumes and would benefit from better search visibility and onboarding support.
    * Recruiting more quality sellers in high-demand categories will increase product variety and competitive pricing.
    * Categories with high order counts but lower revenue can be boosted using product bundles and combo deals.
    * Top sellers' fulfillment speed and packaging standards can serve as a benchmark for the wider seller network.
    """)

elif section == "5. Delivery Analysis":
    st.header("Delivery Performance")
    deliv_df = run_query(DELIVERY_STATUS_QUERY, engine)
    col1, col2 = st.columns(2)
    with col1:
        fig_deliv = px.pie(deliv_df, names="delivery_status", values="order_count", title="On-Time vs Delayed Orders")
        st.plotly_chart(fig_deliv, use_container_width=True)
    with col2:
        fig_score = px.bar(deliv_df, x="delivery_status", y="avg_review_score", title="Average Review Score by Delivery Status")
        st.plotly_chart(fig_score, use_container_width=True)
    st.dataframe(deliv_df, use_container_width=True)

    st.subheader("Key Business Insights")
    st.markdown("""
    * The vast majority of orders are delivered on or before their estimated delivery date, showing reliable core logistics.
    * Delayed orders suffer a sharp drop in average review scores, directly linking delivery speed to customer satisfaction.
    * Long-distance shipments to remote states experience higher transit times and account for most delivery delays.
    * Setting more realistic estimated delivery timelines at checkout can reduce perceived delays and customer frustration.
    * Regularly auditing courier partner SLAs will help identify and replace underperforming shipping carriers.
    """)

elif section == "6. Customer Experience":
    st.header("Customer Experience & Reviews")
    rev_df = run_query(REVIEW_DIST_QUERY, engine)
    fig_rev = px.bar(rev_df, x="review_score", y="count", title="Review Score Distribution (1 to 5)")
    st.plotly_chart(fig_rev, use_container_width=True)

    st.subheader("Key Business Insights")
    st.markdown("""
    * 5-star ratings make up the largest share of customer feedback, confirming strong product and service quality for most orders.
    * There is a noticeable spike in 1-star ratings, which represents the primary pain point in the customer journey.
    * Cross-checking review scores with delivery data shows that most 1-star reviews stem from late deliveries rather than product defects.
    * Fixing last-mile delivery bottlenecks is the single fastest way to improve the platform's overall rating.
    * Proactively reaching out to 1-star and 2-star reviewers with quick support resolution can help recover lost customer trust.
    """)