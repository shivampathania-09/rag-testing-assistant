import os
import json
import pytest
import pickle
import numpy as np
from src.chatbot_engine import ChatbotEngine, load_knowledge_base, generate_embeddings
from sentence_transformers import SentenceTransformer

# ---------------------------------------------------------
# Fixtures
# ---------------------------------------------------------

@pytest.fixture
def mock_knowledge_base(tmp_path):
    """Creates a temporary mock knowledge base JSON file."""
    data = [
        {"question": "What is Python?", "answer": "A programming language."},
        {"question": "What is testing?", "answer": "Finding bugs in software."}
    ]
    file_path = tmp_path / "mock_kb.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    return str(file_path)

@pytest.fixture
def mock_cache_path(tmp_path):
    """Provides a temporary path for the embeddings cache."""
    return str(tmp_path / "mock_cache.pkl")

@pytest.fixture
def engine(mock_knowledge_base, mock_cache_path, monkeypatch):
    """Provides a ChatbotEngine instance initialized with mock data."""
    import src.chatbot_engine as ce
    monkeypatch.setattr(ce, "KNOWLEDGE_BASE_PATH", mock_knowledge_base)
    monkeypatch.setattr(ce, "EMBEDDINGS_CACHE_PATH", mock_cache_path)
    return ce.ChatbotEngine(dataset_path=mock_knowledge_base)

# ---------------------------------------------------------
# 1. Test Dataset Loading
# ---------------------------------------------------------

def test_load_knowledge_base_success(mock_knowledge_base):
    data = load_knowledge_base(mock_knowledge_base)
    assert len(data) == 2
    assert data[0]["question"] == "What is Python?"

def test_load_knowledge_base_not_found():
    with pytest.raises(FileNotFoundError):
        load_knowledge_base("non_existent_file.json")

# ---------------------------------------------------------
# 2. Test Embedding Generation
# ---------------------------------------------------------

def test_generate_embeddings_and_cache(mock_knowledge_base, mock_cache_path):
    data = load_knowledge_base(mock_knowledge_base)
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    # Generate new embeddings and ensure cache is created
    embeddings = generate_embeddings(data, model, mock_cache_path)
    assert len(embeddings) == 2
    assert os.path.exists(mock_cache_path)
    
    # Load from cache and ensure it matches
    embeddings_cached = generate_embeddings(data, model, mock_cache_path)
    assert np.allclose(embeddings, embeddings_cached)

# ---------------------------------------------------------
# 3. Test Semantic Search
# ---------------------------------------------------------

def test_semantic_search_high_match(engine):
    # A query that should match perfectly (> 0.70)
    result = engine.find_best_match("What is Python?", low_threshold=0.50, high_threshold=0.70)
    assert result['matched_question'] == "What is Python?"
    assert result['similarity_score'] > 0.70
    assert result['answer'] == "A programming language."

# ---------------------------------------------------------
# 4. Test Confidence Thresholds
# ---------------------------------------------------------

def test_confidence_threshold_warning(engine, monkeypatch):
    import src.chatbot_engine as ce
    
    # Mock cosine_similarity to force a score of 0.60 (warning threshold)
    def mock_similarity_warning(q_emb, doc_embs):
        return np.array([[0.60, 0.40]])
    
    monkeypatch.setattr(ce, "cosine_similarity", mock_similarity_warning)
    
    result = engine.find_best_match("query", low_threshold=0.50, high_threshold=0.70)
    assert "I may not be fully certain." in result['answer']
    assert "A programming language." in result['answer']

def test_confidence_threshold_unreliable(engine, monkeypatch):
    import src.chatbot_engine as ce
    
    # Mock cosine_similarity to force a score of 0.30 (failure threshold)
    def mock_similarity_low(q_emb, doc_embs):
        return np.array([[0.30, 0.20]])
    
    monkeypatch.setattr(ce, "cosine_similarity", mock_similarity_low)
    
    result = engine.find_best_match("query", low_threshold=0.50, high_threshold=0.70)
    assert result['matched_question'] is None
    assert "Sorry, I couldn't find a reliable answer." in result['answer']

# ---------------------------------------------------------
# 5. Test Invalid Inputs / Edge Cases
# ---------------------------------------------------------

def test_empty_knowledge_base(tmp_path, monkeypatch):
    import src.chatbot_engine as ce
    
    empty_kb = tmp_path / "empty.json"
    with open(empty_kb, "w", encoding="utf-8") as f:
        json.dump([], f)
        
    empty_cache = tmp_path / "empty_cache.pkl"
    
    monkeypatch.setattr(ce, "KNOWLEDGE_BASE_PATH", str(empty_kb))
    monkeypatch.setattr(ce, "EMBEDDINGS_CACHE_PATH", str(empty_cache))
    
    engine = ce.ChatbotEngine(dataset_path=str(empty_kb))
    
    result = engine.find_best_match("Hello?")
    assert result['matched_question'] is None
    assert "Error: Knowledge base is empty" in result['answer']

def test_get_response_wrapper(engine):
    """Test the legacy wrapper used by app.py."""
    response = engine.get_response("What is Python?")
    assert isinstance(response, str)
    assert "A programming language." in response
