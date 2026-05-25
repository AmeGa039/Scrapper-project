import streamlit as st
import json
import pandas as pd
from collections import Counter
import requests

st.set_page_config(page_title="Tech News Dashboard", layout="wide")
st.title("Tech News Dashboard")

# Load data
with open("data.json", "r", encoding="utf-8") as f:
    articles = json.load(f)



# Search articles
search = st.text_input("Search articles")

if search:
    filtered = [
        a for a in articles
        if (
            search.lower() in a.get("title", "").lower()
            or search.lower() in a.get("category", "").lower()
            or search.lower() in a.get("date", "").lower()
        )
    ]
else:
    filtered = articles

if not filtered:
    st.warning("No articles found.")

# Bar chart: Most searched categories
categories = [a.get("category", "Uncategorized") for a in filtered]
category_counts = Counter(categories)
chart_df = pd.DataFrame(category_counts.items(), columns=["Category", "Count"])
if not chart_df.empty:
    st.subheader("Most Searched Categories")
    st.bar_chart(chart_df.set_index("Category"))

# Function to validate image URLs
def is_valid_image_url(url):
    try:
        response = requests.get(url, timeout=5)
        return response.status_code == 200 and "image" in response.headers.get("content-type", "")
    except:
        return False

# Display articles professionally
for article in filtered:
    with st.container():
        cols = st.columns([1, 2])  # Image column, content column

        # Left column: Image
        with cols[0]:
            img = article.get("image")
            if isinstance(img, str) and img.startswith("http") and is_valid_image_url(img):
                st.image(img, width=400) 
            else:
                st.write("🚫 No image")

        # Right column: Text content
        with cols[1]:
            st.markdown(f"### {article.get('title', 'No title')}")
            st.markdown(f"**Category:** {article.get('category', 'Uncategorized')}")
            st.markdown(f"**Date:** {article.get('date', 'No date')}")

            # Styled "Read More" button
            if article.get("link"):
                st.markdown(f"""
                    <a href="{article['link']}" target="_blank" style="
                        background-color:#4CAF50;
                        color:white;
                        padding:6px 12px;
                        text-align:center;
                        text-decoration:none;
                        display:inline-block;
                        border-radius:4px;
                        font-weight:bold;
                        ">Read More</a>
                    """, unsafe_allow_html=True)

        st.markdown("---")