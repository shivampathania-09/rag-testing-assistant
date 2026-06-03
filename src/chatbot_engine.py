import json
import os
import numpy as np
import pickle
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from src.logger import logger

# Configuration Constants
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_NAME = 'all-MiniLM-L6-v2'
KNOWLEDGE_BASE_PATH = os.path.join(BASE_DIR, 'data', 'knowledge_base.json')
EMBEDDINGS_CACHE_PATH = os.path.join(BASE_DIR, 'data', 'question_embeddings.pkl')

def load_knowledge_base(file_path=KNOWLEDGE_BASE_PATH):
    """
    Loads the knowledge base JSON file.
    Returns a list of dictionaries containing questions and answers.
    """
    if not os.path.exists(file_path):
        logger.error(f"Knowledge base not found at {file_path}")
        raise FileNotFoundError(f"Knowledge base not found at {file_path}")
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            logger.info(f"Loaded {len(data)} entries from knowledge base.")
            return data
    except Exception as e:
        logger.exception(f"Failed to load knowledge base: {e}")
        raise

def generate_embeddings(qa_data, model, cache_path=EMBEDDINGS_CACHE_PATH):
    """
    Generates embeddings for every question in the dataset.
    Saves the embeddings to a pickle file for fast reuse on subsequent runs.
    """
    questions = [item['question'] for item in qa_data]
    
    # Try to load existing embeddings from cache to save time
    if os.path.exists(cache_path):
        try:
            with open(cache_path, 'rb') as f:
                cached_data = pickle.load(f)
                # Validate cache matches current dataset size
                if len(cached_data['questions']) == len(questions):
                    logger.info("embeddings loaded from cache.")
                    return cached_data['embeddings']
        except Exception as e:
            logger.warning(f"Cache load failed: {e}. Regenerating embeddings...")

    logger.info("embeddings generated")
    try:
        embeddings = model.encode(questions)
        
        # Save the generated embeddings to cache
        os.makedirs(os.path.dirname(cache_path), exist_ok=True)
        with open(cache_path, 'wb') as f:
            pickle.dump({'questions': questions, 'embeddings': embeddings}, f)
            
        logger.info("Saved generated embeddings to cache.")
        return embeddings
    except Exception as e:
        logger.exception(f"Failed to generate or save embeddings: {e}")
        raise

class ChatbotEngine:
    def __init__(self, dataset_path=KNOWLEDGE_BASE_PATH):
        """Initializes the model, loads data, and prepares embeddings."""
        logger.info("Initializing ChatbotEngine...")
        self.dataset_path = dataset_path
        
        try:
            self.model = SentenceTransformer(MODEL_NAME)
            logger.info(f"Model {MODEL_NAME} loaded successfully.")
        except Exception as e:
            logger.exception(f"Failed to load SentenceTransformer model: {e}")
            raise
        
        # 1. Load Knowledge Base
        self.qa_data = load_knowledge_base(self.dataset_path)
        
        # 2. Generate and Cache Embeddings
        self.question_embeddings = generate_embeddings(self.qa_data, self.model)
        logger.info("ChatbotEngine initialization complete.")

    def find_best_match(self, query, low_threshold=0.50, high_threshold=0.70):
        """
        Takes a user query, calculates similarity against all questions,
        and returns the best match along with metadata.
        """
        if not self.qa_data or self.question_embeddings is None:
            return {
                "matched_question": None,
                "similarity_score": 0.0,
                "answer": "Error: Knowledge base is empty or not loaded."
            }

        # Encode the user's query
        query_embedding = self.model.encode([query])
        
        # Calculate cosine similarity between the query and all dataset questions
        similarities = cosine_similarity(query_embedding, self.question_embeddings)[0]
        
        # Find the best matching index and score
        best_match_idx = int(np.argmax(similarities))
        best_score = float(similarities[best_match_idx])
        
        # Enforce threshold logic
        if best_score < low_threshold:
            return {
                "matched_question": None,
                "similarity_score": best_score,
                "answer": "Sorry, I couldn't find a reliable answer."
            }
            
        # Return the structured match payload
        matched_item = self.qa_data[best_match_idx]
        final_answer = matched_item['answer']
        
        if best_score <= high_threshold:
            final_answer = "I may not be fully certain.\n\n" + final_answer
            
        return {
            "matched_question": matched_item['question'],
            "similarity_score": best_score,
            "answer": final_answer
        }
        
    def get_response(self, query, low_threshold=0.50, high_threshold=0.70):
        """
        Legacy wrapper method used by app.py to just return the answer string.
        """
        result = self.find_best_match(query, low_threshold, high_threshold)
        return result['answer']
