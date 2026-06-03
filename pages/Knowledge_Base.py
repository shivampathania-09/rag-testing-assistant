import os
import json
import pandas as pd
import streamlit as st

# Page Configuration
st.set_page_config(page_title="Knowledge Base", page_icon="📚", layout="wide")

st.title("📚 Admin Knowledge Base Viewer")
st.markdown("Browse, search, and audit the exact Q&A pairs currently stored in the chatbot's brain.")

# Resolve base directory for robust paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_KB_PATH = os.path.join(BASE_DIR, "data", "knowledge_base.json")

# Load the JSON data into a pandas DataFrame
@st.cache_data
def load_kb_data(path=DEFAULT_KB_PATH):
    if not os.path.exists(path):
        return pd.DataFrame()
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    # Convert list of dicts to DataFrame
    return pd.DataFrame(data)

df = load_kb_data()

if df.empty:
    st.warning("The knowledge base is empty or could not be found at `data/knowledge_base.json`.")
else:
    # Keyword filtering
    search_query = st.text_input("🔍 Search by keyword (filters both questions and answers):", "")
    
    if search_query:
        # Perform case-insensitive search across both columns
        filtered_df = df[
            df['question'].str.contains(search_query, case=False, na=False) | 
            df['answer'].str.contains(search_query, case=False, na=False)
        ]
    else:
        filtered_df = df
        
    st.markdown(f"**Showing {len(filtered_df)} of {len(df)} total entries**")
    
    # Display the dataframe with Streamlit's native interactive UI
    st.dataframe(
        filtered_df[['question', 'answer']],
        use_container_width=True,
        hide_index=True,
        height=600 # Makes the table nice and large for reading
    )
