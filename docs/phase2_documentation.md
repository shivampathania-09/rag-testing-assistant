# Phase 2 Implementation Documentation
## Custom Dataset Chatbot

This document provides a comprehensive technical overview of the Phase 2 implementation of the Custom Dataset Chatbot, detailing its architecture, core logic, and optimizations.

## Architecture Overview
The chatbot operates on a lightweight Retrieval-Augmented Generation (RAG) inspired architecture. It utilizes semantic search to map user queries against a predefined, validated knowledge base. The system is split into two primary components:
1. **Core Engine (`src/chatbot_engine.py`)**: Handles data loading, offline embedding generation, semantic similarity calculations, and threshold logic.
2. **User Interfaces**:
   - Web UI (`app.py`): A modern, interactive web application built with Streamlit.
   - CLI (`src/chat_cli.py`): A fast, terminal-based interface for rapid testing.

## Folder Structure
```text
chatbot/
│
├── data/
│   ├── dataset.json            # Original base dataset
│   ├── dataset_enhanced.json   # Expanded dataset (with variations/scenarios)
│   ├── interview_dataset.json  # Interview-specific questions
│   ├── knowledge_base.json     # Final merged and deduplicated knowledge base
│   └── question_embeddings.pkl # Cached vector embeddings for fast startup
│
├── docs/
│   ├── dataset_report.md       # Analytics report for the initial dataset
│   ├── knowledge_base_report.md# Analytics report for the merged knowledge base
│   └── phase2_documentation.md # This document
│
├── src/
│   ├── __init__.py
│   ├── chatbot_engine.py       # Core semantic retrieval logic
│   └── chat_cli.py             # Terminal-based chat interface
│
├── tests/
│   ├── __init__.py
│   └── test_chatbot.py         # Pytest automated suite (96% coverage)
│
├── app.py                      # Streamlit web application
├── generate_dataset.py         # Script used for programmatic data generation
├── merge_datasets.py           # Script used for data consolidation
├── requirements.txt            # Project dependencies
└── .gitignore                  # Git tracking exclusions
```

## Retrieval Workflow
1. **Input Reception**: The user submits a query via the Streamlit UI or the Terminal CLI.
2. **Encoding**: The `ChatbotEngine` converts the raw text query into a high-dimensional vector space.
3. **Similarity Calculation**: Using `scikit-learn`, the engine calculates the cosine similarity between the query vector and all pre-computed vectors in the knowledge base.
4. **Evaluation**: The highest-scoring match is identified and passed through the predefined Confidence Threshold Logic.
5. **Output**: The appropriate answer (or fallback response) is returned and displayed to the user.

## Embedding Model Used
The engine utilizes the **`all-MiniLM-L6-v2`** model provided by the `sentence-transformers` library.
- **Why this model?** It is highly optimized for semantic search and sentence similarity tasks. It offers an excellent balance between performance (speed and memory footprint) and accuracy, making it ideal for local, offline execution without requiring expensive GPUs or third-party API keys.

## Confidence Threshold Logic
To prevent the chatbot from returning irrelevant answers to off-topic questions, strict confidence boundaries are enforced:
- **High Confidence (Similarity > 0.70)**: 
  The engine is confident in the match and returns the answer directly.
- **Medium Confidence (0.50 ≤ Similarity ≤ 0.70)**: 
  The engine returns the best-matched answer but automatically prepends a warning: *"I may not be fully certain."*
- **Low Confidence (Similarity < 0.50)**: 
  The engine rejects the match entirely and returns a safe fallback message: *"Sorry, I couldn't find a reliable answer."*

## Performance Optimizations
1. **Persistent Embedding Caching**: Generating embeddings for 1,176 records takes significant computational time. The engine saves the computed embeddings to a serialized `.pkl` file (`data/question_embeddings.pkl`). On subsequent startups, it bypasses the encoding phase and loads the cache instantly.
2. **Singleton Pattern (Streamlit)**: In `app.py`, the `ChatbotEngine` is instantiated using `@st.cache_resource`. This ensures the AI model and the dataset are loaded into RAM exactly once per server session, preventing memory leaks and sluggish reloads upon user interaction.
3. **Optimized Math Operations**: Cosine similarity is computed across the entire dataset simultaneously via vectorized operations in `numpy` and `scikit-learn`, resolving matches in milliseconds.

## Future Improvements
1. **Generative AI Integration**: Integrate an LLM (e.g., OpenAI API or local LLaMA) to dynamically synthesize and summarize the retrieved answers instead of returning hardcoded JSON text.
2. **Dynamic Knowledge Base Updates**: Create an admin dashboard to allow users to add, edit, or delete QA pairs without needing to manually edit JSON files or rerun the merge scripts.
3. **Vector Database Integration**: If the dataset scales beyond 10,000+ entries, migrate from `.pkl` caching to a dedicated vector database (like ChromaDB or FAISS) for optimized indexing and search speed.
4. **Conversation Context**: Currently, the engine treats every query independently. Implementing conversational memory would allow users to ask follow-up questions (e.g., *"Can you give an example of that?"*).
