import streamlit as st
import random

# Set Streamlit page config
st.set_page_config(page_title="🛍️ E-commerce Recommender & Segmenter", layout="centered")

st.title("🛒 E-commerce Recommender System")
st.markdown("A simple mockup to demonstrate Product Recommendation and Customer Segmentation features.")

# --- Navigation ---
option = st.sidebar.radio("Choose Module", ["📦 Product Recommendation", "👥 Customer Segmentation"])

# --- 1️⃣ Product Recommendation ---
if option == "📦 Product Recommendation":
    st.header("📦 Product Recommendation")
    product_input = st.text_input("Enter a product name:", "")

    if st.button("🔍 Get Recommendations"):
        if product_input.strip() == "":
            st.warning("Please enter a valid product name.")
        else:
            st.success(f"Recommendations for **{product_input}**:")
            # Dummy product list
            dummy_products = [
                f"{product_input} Pro Max",
                f"{product_input} Ultra",
                f"{product_input} Mini Edition",
                f"{product_input} with Accessories",
                f"{product_input} Combo Pack"
            ]
            # Shuffle and pick 5
            recommendations = random.sample(dummy_products, 5)
            for i, prod in enumerate(recommendations, 1):
                st.markdown(f"**{i}. {prod}**")

# --- 2️⃣ Customer Segmentation ---
elif option == "👥 Customer Segmentation":
    st.header("👥 Customer Segmentation")
    st.markdown("Enter RFM (Recency, Frequency, Monetary) values:")

    recency = st.number_input("Recency (in days)", min_value=0, value=10)
    frequency = st.number_input("Frequency (number of purchases)", min_value=0, value=5)
    monetary = st.number_input("Monetary (total spend)", min_value=0, value=500)

    if st.button("📊 Predict Cluster"):
        segments = ["High-Value", "Regular", "Occasional", "At-Risk"]
        predicted_segment = random.choice(segments)

        st.success("Prediction Complete!")
        st.markdown(f"🎯 **Segment**: `{predicted_segment}`")

        # Optional visual touch
        st.balloons()
