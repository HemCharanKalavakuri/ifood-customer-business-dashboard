import streamlit as st
import pandas as pd
import plotly.express as px


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="iFood Customer Dashboard",
    page_icon="🍽️",
    layout="wide"
)


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

df = pd.read_csv("final_data.csv")


# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("🍽️ iFood Customer Performance Dashboard")

st.markdown("---")


# --------------------------------------------------
# SIDEBAR - EDUCATION FILTER
# --------------------------------------------------

st.sidebar.header("🔎 Filters")

education_options = sorted(
    df["education"].dropna().unique()
)

selected_education = st.sidebar.multiselect(
    "education",
    education_options,
    default=education_options
)


# --------------------------------------------------
# FILTER DATA
# --------------------------------------------------

filtered_df = df[
    df["education"].isin(selected_education)
]


# --------------------------------------------------
# KPI CALCULATIONS
# --------------------------------------------------

total_customers = filtered_df.shape[0]

total_spending = filtered_df["MntTotal"].sum()

average_income = filtered_df["Income"].mean()

average_tenure = filtered_df["Customer_Days"].mean()


# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "👥 Total Customers",
        f"{total_customers:,}"
    )

with col2:
    st.metric(
        "💰 Total Spending",
        f"{total_spending:,.0f}"
    )

with col3:
    st.metric(
        "💵 Average Income",
        f"{average_income:,.0f}"
    )

with col4:
    st.metric(
        "📅 Average Customer Tenure",
        f"{average_tenure:,.0f} days"
    )


st.markdown("---")


# --------------------------------------------------
# 1. SPENDING BY PRODUCT
# --------------------------------------------------

st.subheader("📊 Spending by Product")

product_spending = pd.DataFrame({
    "Product": [
        "Wines",
        "Fruits",
        "Meat",
        "Fish",
        "Sweets",
        "Gold"
    ],

    "Spending": [
        filtered_df["MntWines"].sum(),
        filtered_df["MntFruits"].sum(),
        filtered_df["MntMeatProducts"].sum(),
        filtered_df["MntFishProducts"].sum(),
        filtered_df["MntSweetProducts"].sum(),
        filtered_df["MntGoldProds"].sum()
    ]
})

product_spending = product_spending.sort_values(
    "Spending",
    ascending=True
)

fig_product = px.bar(
    product_spending,
    x="Spending",
    y="Product",
    orientation="h",
    title="Total Spending by Product",
    labels={
        "Spending": "Total Spending",
        "Product": "Product"
    }
)

st.plotly_chart(
    fig_product,
    use_container_width=True,
    key="product_spending_chart"
)


# --------------------------------------------------
# 2. CUSTOMERS BY MARITAL STATUS
# --------------------------------------------------

st.subheader("👥 Customers by Marital Status")

marital_counts = (
    filtered_df["marital_status"]
    .value_counts()
    .reset_index()
)

marital_counts.columns = [
    "marital_status",
    "Customer_Count"
]

fig_marital = px.bar(
    marital_counts,
    x="marital_status",
    y="Customer_Count",
    title="Customers by Marital Status",
    labels={
        "marital_status": "Marital Status",
        "Customer_Count": "Number of Customers"
    }
)

st.plotly_chart(
    fig_marital,
    use_container_width=True,
    key="marital_status_chart"
)


# --------------------------------------------------
# 3. PURCHASES BY CHANNEL
# --------------------------------------------------

st.subheader("🛒 Purchases by Channel")

purchase_channels = pd.DataFrame({
    "Channel": [
        "Web",
        "Catalog",
        "Store"
    ],

    "Purchases": [
        filtered_df["NumWebPurchases"].sum(),
        filtered_df["NumCatalogPurchases"].sum(),
        filtered_df["NumStorePurchases"].sum()
    ]
})

fig_channel = px.bar(
    purchase_channels,
    x="Channel",
    y="Purchases",
    title="Purchases by Channel",
    labels={
        "Channel": "Purchase Channel",
        "Purchases": "Total Purchases"
    }
)

st.plotly_chart(
    fig_channel,
    use_container_width=True,
    key="purchase_channel_chart"
)