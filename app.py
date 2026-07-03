import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.graph_objects as go
import plotly.express as px

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="Restaurant Revenue Prediction",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# LOAD MODEL
# -----------------------------
model = joblib.load("model/model.pkl")
feature_names = joblib.load("model/feature_names.pkl")

# Load dataset for dashboard
df = pd.read_csv("restaurant_revenue_dataset_10000.csv")

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<style>

.main{
    background:#f5f7fb;
}

.header-box{
background: linear-gradient(135deg,#FF6B35,#F7931E);
padding:30px;
border-radius:18px;
color:white;
box-shadow:0px 8px 20px rgba(0,0,0,0.25);
}

.metric-card{
background:white;
padding:20px;
border-radius:15px;
box-shadow:0px 5px 15px rgba(0,0,0,0.15);
text-align:center;
}

.section-title{
font-size:30px;
font-weight:bold;
color:#222;
padding-top:15px;
padding-bottom:10px;
}

.small-text{
font-size:15px;
color:#555;
}

.footer{
text-align:center;
padding:20px;
color:gray;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("🍽️ Restaurant Revenue Predictor")

st.sidebar.markdown("---")

st.sidebar.info("""
### 📌 Project

Predict annual restaurant revenue using Machine Learning.

### 🤖 Model Used

Linear Regression

### 📊 Dataset

10,000 Restaurants

### 👨‍💻 Developed By

Sejal Patole
""")

st.sidebar.markdown("---")

st.sidebar.success("Model Loaded Successfully ✅")

# -----------------------------
# HEADER
# -----------------------------
st.markdown("""
<div class='header-box'>

<h1>🍽️ Restaurant Revenue Prediction Dashboard</h1>

<p style='font-size:18px;'>

Predict restaurant revenue using business insights and machine learning.

</p>

</div>
""", unsafe_allow_html=True)

st.write("")

# -----------------------------
# KPI CARDS
# -----------------------------
col1,col2,col3,col4=st.columns(4)

with col1:
    st.markdown(f"""
    <div class="metric-card">
    <h3>🏙 Cities</h3>
    <h2>{df['City'].nunique()}</h2>
    </div>
    """,unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
    <h3>🍕 Cuisines</h3>
    <h2>{df['Cuisine_Type'].nunique()}</h2>
    </div>
    """,unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
    <h3>📈 Avg Revenue</h3>
    <h2>₹ {int(df['Annual_Revenue'].mean()):,}</h2>
    </div>
    """,unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="metric-card">
    <h3>⭐ Avg Rating</h3>
    <h2>{round(df['Google_Rating'].mean(),1)}</h2>
    </div>
    """,unsafe_allow_html=True)

st.write("")
st.markdown("<div class='section-title'>📊 Business Dashboard</div>", unsafe_allow_html=True)

# ==========================================================
# PREDICTION CENTER
# ==========================================================

st.markdown(
    "<div class='section-title'>🎯 Revenue Prediction Center</div>",
    unsafe_allow_html=True
)

left_col, right_col = st.columns(2)

# -----------------------
# LEFT COLUMN
# -----------------------

with left_col:

    city = st.selectbox(
        "🏙️ Select City",
        sorted(df["City"].unique())
    )

    cuisine = st.selectbox(
        "🍕 Cuisine Type",
        sorted(df["Cuisine_Type"].unique())
    )

    average_meal_price = st.slider(
        "🍽️ Average Meal Price (₹)",
        150,
        1200,
        500
    )

    seating_capacity = st.slider(
        "🪑 Seating Capacity",
        20,
        180,
        80
    )

    years = st.slider(
        "📅 Years in Business",
        1,
        30,
        10
    )

    rating = st.slider(
        "⭐ Google Rating",
        2.5,
        5.0,
        4.0,
        0.1
    )

# -----------------------
# RIGHT COLUMN
# -----------------------

with right_col:

    followers = st.number_input(
        "📱 Social Media Followers",
        500,
        100000,
        25000
    )

    reservations = st.slider(
        "📅 Weekend Reservations",
        10,
        500,
        150
    )

    staff = st.slider(
        "👨‍🍳 Staff Count",
        5,
        60,
        20
    )

    delivery = st.selectbox(
        "🚚 Delivery Service",
        ["Yes", "No"]
    )

    marketing = st.slider(
        "📢 Marketing Budget (₹)",
        10000,
        300000,
        50000
    )

    health = st.slider(
        "🏥 Health Inspection Score",
        60,
        100,
        85
    )

st.write("")

predict = st.button(
    "🚀 Predict Restaurant Revenue",
    use_container_width=True
)

# ==========================================================
# PREDICTION
# ==========================================================

if predict:

    input_df = pd.DataFrame({

        "Average_Meal_Price":[average_meal_price],
        "Seating_Capacity":[seating_capacity],
        "Years_in_Business":[years],
        "Google_Rating":[rating],
        "Social_Media_Followers":[followers],
        "Weekend_Reservations":[reservations],
        "Staff_Count":[staff],
        "Marketing_Budget":[marketing],
        "Health_Inspection_Score":[health],
        "City":[city],
        "Cuisine_Type":[cuisine],
        "Delivery_Service":[delivery]

    })

    # One Hot Encoding

    input_df = pd.get_dummies(
        input_df,
        columns=["City","Cuisine_Type","Delivery_Service"]
    )

    input_df = input_df.reindex(
        columns=feature_names,
        fill_value=0
    )

    prediction = model.predict(input_df)[0]

    monthly = prediction / 12

    daily = prediction / 365

    st.success("Prediction Generated Successfully ✅")

    a,b,c = st.columns(3)

    with a:

        st.metric(
            "💰 Annual Revenue",
            f"₹ {prediction:,.0f}"
        )

    with b:

        st.metric(
            "📅 Monthly Revenue",
            f"₹ {monthly:,.0f}"
        )

    with c:

        st.metric(
            "☀️ Daily Revenue",
            f"₹ {daily:,.0f}"
        )

# ==========================================================
# BUSINESS HEALTH SCORE
# ==========================================================

    st.write("")

    score = (
        rating * 15 +
        (health / 100) * 25 +
        (followers / 100000) * 20 +
        (reservations / 500) * 20 +
        (marketing / 300000) * 20
    )

    score = round(score, 1)

    st.markdown("## 🏆 Business Health Score")

    score_col1, score_col2 = st.columns([1, 2])

    with score_col1:
        st.metric("Business Score", f"{score}/100")

        if score >= 85:
            st.success("🌟 Excellent Business Potential")
        elif score >= 70:
            st.info("📈 Good Growth Potential")
        elif score >= 50:
            st.warning("⚠️ Average Performance")
        else:
            st.error("🚨 Needs Improvement")

    with score_col2:

        gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=score,
            title={"text": "Business Health"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "darkgreen"},
                "steps": [
                    {"range": [0, 50], "color": "#ffb3b3"},
                    {"range": [50, 70], "color": "#ffe699"},
                    {"range": [70, 85], "color": "#b6fcb6"},
                    {"range": [85, 100], "color": "#66ff99"}
                ]
            }
        ))

        gauge.update_layout(height=320)

        st.plotly_chart(gauge, use_container_width=True)

    st.write("")

    st.markdown("## 💡 Smart Business Recommendations")

    recommendations = []

    if rating < 4:
        recommendations.append("⭐ Improve Google ratings through better customer service.")

    if marketing < 50000:
        recommendations.append("📢 Increase your marketing budget to attract more customers.")

    if followers < 20000:
        recommendations.append("📱 Build a stronger social media presence.")

    if reservations < 150:
        recommendations.append("📅 Introduce weekend offers to boost reservations.")

    if seating_capacity < 50:
        recommendations.append("🪑 Consider expanding seating capacity.")

    if delivery == "No":
        recommendations.append("🚚 Start a delivery service to increase revenue opportunities.")

    if health < 80:
        recommendations.append("🏥 Improve hygiene standards to achieve a higher inspection score.")

    if not recommendations:
        st.success("🎉 Excellent! Your restaurant already shows strong business potential.")

    else:
        for item in recommendations:
            st.write("✅", item)

# ==========================================================
# DATASET ANALYTICS
# ==========================================================

st.markdown("<div class='section-title'>📊 Dataset Analytics</div>", unsafe_allow_html=True)

chart1, chart2 = st.columns(2)

with chart1:

    fig_city = px.bar(
        df.groupby("City")["Annual_Revenue"].mean().reset_index(),
        x="City",
        y="Annual_Revenue",
        color="Annual_Revenue",
        title="Average Revenue by City"
    )

    st.plotly_chart(fig_city, use_container_width=True)

with chart2:

    fig_cuisine = px.pie(
        df,
        names="Cuisine_Type",
        title="Cuisine Distribution"
    )

    st.plotly_chart(fig_cuisine, use_container_width=True)

st.write("")

fig_rating = px.scatter(
    df,
    x="Google_Rating",
    y="Annual_Revenue",
    color="Cuisine_Type",
    hover_data=["City"],
    title="Google Rating vs Annual Revenue"
)

st.plotly_chart(fig_rating, use_container_width=True)

# ==========================================================
# BUSINESS SUMMARY
# ==========================================================

st.markdown("<div class='section-title'>📌 Business Summary</div>", unsafe_allow_html=True)

summary1, summary2, summary3 = st.columns(3)

with summary1:
    st.info(f"""
### 📈 Average Revenue

₹ {df['Annual_Revenue'].mean():,.0f}
""")

with summary2:
    st.success(f"""
### ⭐ Average Google Rating

{df['Google_Rating'].mean():.2f} / 5
""")

with summary3:
    st.warning(f"""
### 🪑 Average Seating Capacity

{df['Seating_Capacity'].mean():.0f} Seats
""")

st.write("")

# ==========================================================
# DATASET EXPLORER
# ==========================================================

st.markdown("<div class='section-title'>📂 Dataset Explorer</div>", unsafe_allow_html=True)

show_data = st.checkbox("Show Dataset Preview")

if show_data:
    st.dataframe(df.head(20), use_container_width=True)

st.write("")

# ==========================================================
# DOWNLOAD DATASET
# ==========================================================

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Dataset (CSV)",
    data=csv,
    file_name="restaurant_revenue_dataset.csv",
    mime="text/csv",
    use_container_width=True
)

st.write("")

# ==========================================================
# PROJECT INFORMATION
# ==========================================================

with st.expander("ℹ️ About This Project"):

    st.markdown("""
### 🍽️ Restaurant Revenue Prediction

This application predicts the annual revenue of a restaurant using
Machine Learning.

### 🚀 Technologies Used

- Python
- Streamlit
- Scikit-Learn
- Pandas
- NumPy
- Plotly

### 🤖 Machine Learning Model

Linear Regression

### 📊 Dataset

Synthetic Restaurant Revenue Dataset (10,000 Records)

### 🎯 Target Variable

Annual Revenue
""")

# ==========================================================
# FOOTER
# ==========================================================

st.markdown("---")

st.markdown(
"""
<div style='text-align:center;color:gray;'>

Made with ❤️ using Streamlit & Machine Learning

<br><br>

© 2026 Restaurant Revenue Prediction Dashboard

</div>
""",
unsafe_allow_html=True
)