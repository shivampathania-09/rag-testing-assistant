import streamlit as st
import time
from src.chatbot_engine import ChatbotEngine
from src.chat_logger import ChatLogger
from src.feedback_manager import FeedbackManager
from src.export_manager import export_to_json, export_to_csv
from src.logger import logger

# 1. Page Configuration
st.set_page_config(
    page_title="Software Testing Assistant",
    page_icon="🧪",
    layout="wide"
)

# 2. Custom CSS for a clean modern layout
st.markdown("""
<style>
    /* Professional Header styling */
    .header-container {
        padding: 1.5rem 0 1rem 0;
        border-bottom: 2px solid #eaeaea;
        margin-bottom: 2rem;
    }
    .header-title {
        font-weight: 800;
        font-size: 2.2rem;
        margin: 0;
        color: #1f1f1f;
        letter-spacing: -0.5px;
    }
    .header-subtitle {
        color: #666;
        font-size: 1.1rem;
        margin-top: 0.5rem;
    }

    /* Confidence Badge */
    .confidence-badge {
        font-size: 0.8em;
        background-color: #f0f2f6;
        color: #555555;
        padding: 4px 10px;
        border-radius: 12px;
        margin-top: 10px;
        display: inline-block;
        font-weight: bold;
        border: 1px solid #ddd;
    }
    
    /* Footer */
    .footer {
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        background-color: rgba(255, 255, 255, 0.9);
        color: #888;
        text-align: center;
        padding: 12px;
        font-size: 0.85rem;
        border-top: 1px solid #eaeaea;
        z-index: 100;
    }

    /* Dark Mode Support */
    @media (prefers-color-scheme: dark) {
        .header-container { border-bottom: 2px solid #333; }
        .header-title { color: #ffffff; }
        .header-subtitle { color: #aaaaaa; }
        
        .confidence-badge {
            background-color: #262730;
            color: #cccccc;
            border: 1px solid #444;
        }
        
        .footer {
            background-color: rgba(14, 17, 23, 0.9);
            border-top: 1px solid #333;
            color: #aaa;
        }
    }
</style>
""", unsafe_allow_html=True)

# 3. Load Engine (Cached to only run once per server session)
@st.cache_resource(show_spinner="Loading AI Engine & Knowledge Base...")
def load_engine():
    return ChatbotEngine()

def handle_feedback(idx, question, answer, confidence, feedback_type):
    """Callback to save feedback and update state to hide buttons."""
    logger.info(f"User submitted feedback: {feedback_type} for question: {question[:50]}...")
    st.session_state.feedback_manager.save_feedback(question, answer, confidence, feedback_type)
    st.session_state.messages[idx]["feedback_given"] = True
    st.toast("Thank you for your feedback! 👍" if feedback_type == "Helpful" else "Thanks for the feedback! We'll improve this. 🛠️")

def main():
    # 4. Professional Header
    st.markdown('''
    <div class="header-container">
        <h1 class="header-title">🧪 Software Testing Assistant</h1>
        <div class="header-subtitle">Your AI-powered QA expert. Ask me anything about Software Testing, Selenium, Agile, and more!</div>
    </div>
    ''', unsafe_allow_html=True)

    try:
        engine = load_engine()
        # Only log startup if we are initializing a fresh session
        if "messages" not in st.session_state:
            logger.info("Streamlit application session started successfully.")
    except Exception as e:
        logger.critical(f"Critical failure loading chatbot engine: {e}")
        st.error(f"Failed to load the chatbot engine. Please check the logs.")
        return

    # 5. Use session state to maintain conversation history
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": "Hello! I am your Software Testing Assistant. How can I help you today?", "confidence": None, "feedback_given": True}
        ]
        
    # Sidebar for Exporting Conversation
    with st.sidebar:
        st.header("💾 Export Conversation")
        st.markdown("Save a copy of your chat history locally.")
        if len(st.session_state.messages) > 1:
            json_data = export_to_json(st.session_state.messages)
            st.download_button(
                label="Download JSON",
                data=json_data,
                file_name="chat_history.json",
                mime="application/json",
                use_container_width=True
            )
            
            csv_data = export_to_csv(st.session_state.messages)
            st.download_button(
                label="Download CSV",
                data=csv_data,
                file_name="chat_history.csv",
                mime="text/csv",
                use_container_width=True
            )
        else:
            st.info("Start chatting to enable exports!")
        
    # Initialize the logger once per session
    if "chat_logger" not in st.session_state:
        st.session_state.chat_logger = ChatLogger()
        
    # Initialize the feedback manager
    if "feedback_manager" not in st.session_state:
        st.session_state.feedback_manager = FeedbackManager()

    # Display previous chat messages
    for idx, msg in enumerate(st.session_state.messages):
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg.get("confidence") is not None:
                st.markdown(f'<div class="confidence-badge">Confidence: {msg["confidence"]}%</div>', unsafe_allow_html=True)
                
            # Render feedback buttons for assistant messages that haven't received feedback yet
            if msg["role"] == "assistant" and msg.get("confidence") is not None and not msg.get("feedback_given"):
                prev_user_msg = st.session_state.messages[idx-1]["content"] if idx > 0 else "N/A"
                st.markdown("<br>", unsafe_allow_html=True) # Spacer
                col1, col2, _ = st.columns([1, 1, 6])
                
                if col1.button("👍 Helpful", key=f"up_{idx}"):
                    handle_feedback(idx, prev_user_msg, msg["content"], msg["confidence"], "Helpful")
                    st.rerun()
                if col2.button("👎 Not Helpful", key=f"down_{idx}"):
                    handle_feedback(idx, prev_user_msg, msg["content"], msg["confidence"], "Not Helpful")
                    st.rerun()

    # 6. Allow users to ask questions
    if prompt := st.chat_input("Ask a testing question..."):
        
        # Handle empty input gracefully
        if not prompt.strip():
            return
            
        logger.info(f"User asked query: {prompt}")
            
        # Display user message in chat message container
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # 7. Generate and display chatbot answer
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    # Connect with chatbot_engine.py
                    result = engine.find_best_match(prompt, low_threshold=0.50, high_threshold=0.70)
                    
                    answer = result["answer"]
                    score = result["similarity_score"]
                    confidence_pct = round(score * 100) if result["matched_question"] else None
                    
                    logger.info(f"Engine replied with confidence {confidence_pct}%")

                    # Simulated streaming effect
                    message_placeholder = st.empty()
                    full_response = ""
                    
                    # Split by space to simulate typing, but preserve newlines
                    chunks = answer.replace('\\n', ' \\n ').split(' ')
                    for chunk in chunks:
                        if chunk == '\\n':
                            full_response += '\\n'
                        else:
                            full_response += chunk + " "
                        time.sleep(0.02)
                        message_placeholder.markdown(full_response + "▌")
                    
                    message_placeholder.markdown(full_response)
                    
                    # 8. Display confidence score
                    if confidence_pct is not None:
                        st.markdown(f'<div class="confidence-badge">Confidence: {confidence_pct}%</div>', unsafe_allow_html=True)
                except Exception as e:
                    logger.exception(f"Error generating response for query '{prompt}': {e}")
                    st.error("Sorry, I encountered an internal error while processing your request.")
                    return

        # Add assistant response to chat history
        st.session_state.messages.append({
            "role": "assistant", 
            "content": full_response.strip(),
            "confidence": confidence_pct,
            "feedback_given": False
        })
        
        # Log the interaction to disk
        st.session_state.chat_logger.log_interaction(
            question=prompt,
            answer=full_response.strip(),
            confidence=confidence_pct
        )

    # 6. Render Footer
    st.markdown('<div class="footer">Developed by Antigravity</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()
