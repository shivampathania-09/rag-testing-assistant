import os
import json
from datetime import datetime
from src.logger import logger

class ChatLogger:
    """
    Logs chat interactions to a JSON file on disk.
    Creates a unique log file per session.
    """
    def __init__(self, log_dir=None):
        if log_dir is None:
            BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            log_dir = os.path.join(BASE_DIR, "data", "chat_logs")
            
        self.log_dir = log_dir
        try:
            # Automatically create folders if missing
            os.makedirs(self.log_dir, exist_ok=True)
            
            # Generate a unique session ID based on current timestamp
            session_id = datetime.now().strftime("session_%Y%m%d_%H%M%S")
            self.log_file_path = os.path.join(self.log_dir, f"{session_id}.json")
            
            # Initialize an empty log structure
            self.logs = []
            self._save()
        except Exception as e:
            logger.error(f"Failed to initialize ChatLogger: {e}")

    def log_interaction(self, question, answer, confidence):
        """
        Records a single interaction containing the question, answer, score, and timestamp.
        """
        interaction = {
            "timestamp": datetime.now().isoformat(),
            "user_question": question,
            "bot_answer": answer,
            "confidence_score": confidence
        }
        self.logs.append(interaction)
        
        # Instantly save to disk so logs aren't lost if the app crashes
        self._save()
        
    def _save(self):
        """Helper method to write the JSON array to disk."""
        try:
            with open(self.log_file_path, 'w', encoding='utf-8') as f:
                json.dump(self.logs, f, indent=4, ensure_ascii=False)
        except Exception as e:
            logger.exception(f"Failed to save chat log to {self.log_file_path}: {e}")
