import os
import json
from datetime import datetime
from src.logger import logger

class FeedbackManager:
    """
    Manages user feedback (thumbs up/down) and stores it in a JSON file.
    """
    def __init__(self, file_path=None):
        if file_path is None:
            BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            file_path = os.path.join(BASE_DIR, "data", "feedback.json")
            
        self.file_path = file_path
        
        try:
            os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
            if not os.path.exists(self.file_path):
                with open(self.file_path, 'w', encoding='utf-8') as f:
                    json.dump([], f)
        except Exception as e:
            logger.error(f"Failed to initialize FeedbackManager: {e}")
                
    def save_feedback(self, question, answer, confidence, feedback_type):
        """
        Saves a feedback record to the JSON file.
        """
        record = {
            "timestamp": datetime.now().isoformat(),
            "question": question,
            "answer": answer,
            "confidence_score": confidence,
            "feedback": feedback_type
        }
        
        try:
            # Read existing feedback
            try:
                with open(self.file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                data = []
                
            # Append new feedback
            data.append(record)
            
            # Save back to file
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
                
            logger.info(f"Feedback saved successfully: {feedback_type}")
        except Exception as e:
            logger.exception(f"Failed to save feedback: {e}")
