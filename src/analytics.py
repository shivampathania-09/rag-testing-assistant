import os
import json
import glob
from collections import Counter

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_LOG_DIR = os.path.join(BASE_DIR, "data", "chat_logs")
DEFAULT_FEEDBACK_PATH = os.path.join(BASE_DIR, "data", "feedback.json")

def load_chat_logs(log_dir=DEFAULT_LOG_DIR):
    """Loads all JSON files from the chat logs directory."""
    logs = []
    if not os.path.exists(log_dir):
        return logs
    for file_path in glob.glob(os.path.join(log_dir, "*.json")):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                logs.append(json.load(f))
        except Exception:
            pass
    return logs

def load_feedback(file_path=DEFAULT_FEEDBACK_PATH):
    """Loads the feedback JSON file."""
    if not os.path.exists(file_path):
        return []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return []

def get_analytics_data():
    """Aggregates all metrics required for the dashboard."""
    chat_logs = load_chat_logs()
    feedback_data = load_feedback()
    
    # 1. Total conversations
    total_conversations = len(chat_logs)
    
    all_questions = []
    total_confidence = 0
    confidence_count = 0
    
    for session in chat_logs:
        for interaction in session:
            # Aggregate questions
            question = interaction.get("user_question")
            if question:
                all_questions.append(question.strip())
            
            # Aggregate confidence
            conf = interaction.get("confidence_score")
            if conf is not None:
                total_confidence += conf
                confidence_count += 1
                
    # 2. Total questions asked
    total_questions = len(all_questions)
    
    # 3. Most common questions (Top 10)
    question_counts = Counter(all_questions).most_common(10)
    
    # 4. Average confidence score
    avg_confidence = (total_confidence / confidence_count * 100) if confidence_count > 0 else 0
    
    # 5 & 6. Helpful / Unhelpful feedback percentages
    total_feedback = len(feedback_data)
    helpful_count = sum(1 for item in feedback_data if item.get("feedback") == "Helpful")
    unhelpful_count = total_feedback - helpful_count
    
    helpful_pct = (helpful_count / total_feedback * 100) if total_feedback > 0 else 0
    unhelpful_pct = (unhelpful_count / total_feedback * 100) if total_feedback > 0 else 0
    
    return {
        "total_conversations": total_conversations,
        "total_questions": total_questions,
        "most_common_questions": question_counts,
        "avg_confidence": round(avg_confidence, 1),
        "helpful_pct": round(helpful_pct, 1),
        "unhelpful_pct": round(unhelpful_pct, 1),
        "total_feedback": total_feedback
    }
