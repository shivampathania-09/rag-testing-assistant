import sys
import os
import streamlit as st

# Ensure the root 'chatbot' directory is in the path to allow importing from src
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.analytics import get_analytics_data

# Page Configuration
st.set_page_config(page_title="Chatbot Analytics", page_icon="📊", layout="wide")

st.title("📊 Chatbot Analytics Dashboard")
st.markdown("Monitor the performance, usage, and user feedback of your Software Testing Assistant.")

# Fetch Aggregated Data
data = get_analytics_data()

# ==========================================
# Row 1: Core Metrics
# ==========================================
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Conversations", data["total_conversations"])
with col2:
    st.metric("Total Questions Asked", data["total_questions"])
with col3:
    st.metric("Average Confidence Score", f"{data['avg_confidence']}%")

st.divider()

# ==========================================
# Row 2: Feedback Statistics
# ==========================================
st.subheader("User Feedback Statistics")
if data["total_feedback"] > 0:
    col4, col5, col6 = st.columns(3)
    with col4:
        st.metric("Total Feedback Received", data["total_feedback"])
    with col5:
        st.metric("👍 Helpful", f"{data['helpful_pct']}%")
    with col6:
        st.metric("👎 Not Helpful", f"{data['unhelpful_pct']}%")
        
    # Quick visual representation
    st.progress(data['helpful_pct'] / 100, text=f"{data['helpful_pct']}% Positive Feedback Ratio")
else:
    st.info("No user feedback has been submitted yet.")

st.divider()

# ==========================================
# Row 3: Most Common Questions
# ==========================================
st.subheader("Top 10 Most Common Questions")
if data["most_common_questions"]:
    for question, count in data["most_common_questions"]:
        st.markdown(f"- **{question}** (Asked {count} times)")
else:
    st.info("No questions have been logged yet.")
