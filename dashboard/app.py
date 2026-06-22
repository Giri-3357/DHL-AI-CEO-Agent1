


import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="DHL AI CEO Strategic Intelligence Agent",
    layout="wide"
)

# Load Excel File
df = pd.read_excel("data/DHL_Project_Dataset_150_Documents.xlsx")

# Title
st.title("🚚 DHL AI CEO Strategic Intelligence Agent")

st.markdown("---")

# Company Overview
st.header("📊 Company Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Company", "DHL")

with col2:
    st.metric("Industry", "Logistics")

with col3:
    st.metric("Documents", len(df))

with col4:
    st.metric("Sources", df["Source"].nunique())

st.markdown("---")

# Market Intelligence
st.header("🌍 Market Intelligence")

st.dataframe(df.head(20))

st.markdown("---")

# Opportunity Monitor
st.header("🚀 Opportunity Monitor")

opportunities = df[df["Category"] == "Opportunity"]

st.dataframe(opportunities)

st.markdown("---")

# Risk Monitor
st.header("⚠️ Risk Monitor")

risks = df[df["Category"] == "Risk"]

st.dataframe(risks)

st.markdown("---")

# Sentiment Analysis
st.header("😊 Sentiment Analysis")

sentiment_counts = df["Sentiment"].value_counts()

fig = px.pie(
    values=sentiment_counts.values,
    names=sentiment_counts.index,
    title="Sentiment Distribution"
)

st.plotly_chart(fig)

st.markdown("---")

# Strategic Recommendations
st.header("🎯 Strategic Recommendations")

recommendations = pd.DataFrame({
    "Recommendation":[
        "Increase AI Logistics Investment",
        "Expand Green Logistics",
        "Improve Cybersecurity",
        "Warehouse Automation",
        "Monitor Amazon Logistics"
    ],
    "Priority":[
        "High",
        "High",
        "High",
        "Medium",
        "Medium"
    ],
    "Expected Impact":[
        "Cost Reduction",
        "Sustainability Growth",
        "Risk Reduction",
        "Higher Efficiency",
        "Competitive Advantage"
    ]
})

st.dataframe(recommendations)

st.markdown("---")

# CEO Strategic Intelligence Assistant

st.header("👔 CEO Strategic Intelligence Assistant")

selected_question = st.selectbox(
    "Select a CEO Question",
    [
        "What are the major opportunities for DHL?",
        "What are the biggest risks?",
        "What are competitors doing?",
        "Which technologies or trends should management monitor?",
        "What strategic actions should be prioritized?",
        "What evidence supports these recommendations?"
    ]
)

if selected_question == "What are the major opportunities for DHL?":

    st.write("### Answer")

    st.write("""
    DHL has several major opportunities:

    • AI-Powered Logistics

    • Warehouse Automation

    • Green Logistics

    • E-Commerce Growth

    • Expansion into Emerging Markets

    These opportunities can improve efficiency,
    reduce costs and increase revenue.
    """)

elif selected_question == "What are the biggest risks?":

    st.write("### Answer")

    st.write("""
    DHL faces several major risks:

    • Fuel Price Increases

    • Amazon Logistics Expansion

    • Cybersecurity Threats

    • Supply Chain Disruptions

    • Economic Slowdown

    These risks can increase operational costs
    and reduce profitability.
    """)

elif selected_question == "What are competitors doing?":

    st.write("### Answer")

    st.write("""
    Competitors are heavily investing in technology.

    Amazon Logistics:
    Expanding logistics infrastructure.

    FedEx:
    Investing in automation.

    UPS:
    Investing in digital transformation.

    DHL should continue investing in innovation
    to remain competitive.
    """)

elif selected_question == "Which technologies or trends should management monitor?":

    st.write("### Answer")

    st.write("""
    Important technologies and trends include:

    • Artificial Intelligence

    • Predictive Analytics

    • Warehouse Robotics

    • Autonomous Delivery

    • Green Logistics

    • Supply Chain Digitization

    These technologies are transforming the logistics industry.
    """)

elif selected_question == "What strategic actions should be prioritized?":

    st.write("### Answer")

    st.write("""
    Recommended actions:

    1. Increase AI Investment

    2. Expand Green Logistics

    3. Improve Cybersecurity

    4. Invest in Warehouse Automation

    5. Monitor Competitor Activities

    Priority Level: HIGH
    """)

elif selected_question == "What evidence supports these recommendations?":

    st.write("### Answer")

    st.write("""
    Evidence comes from:

    • DHL News

    • Reuters Reports

    • Industry Reports

    • Competitor Analysis

    The evidence shows increasing investment
    in AI, automation and sustainability across the logistics industry.
    """)





st.markdown("---")

# Final CEO Decision
st.header("🏆 CEO Final Recommendation")

st.info("""
If I were the CEO of DHL today,
I would prioritize AI-driven logistics,
green transportation initiatives,
and cybersecurity improvements.

These actions would reduce costs,
improve delivery efficiency,
and strengthen DHL's competitive advantage.
""")