# Software Testing Chatbot - Performance & Benchmark Report

This document outlines the performance metrics of the current v1.0 architecture, running locally using an offline vector retrieval engine (`sentence-transformers` and `scikit-learn`). 

The benchmarks were calculated via `tracemalloc` and `time` standard libraries under simulated load conditions.

## 1. System Metrics (Local Execution)

| Metric | Result | Description |
|--------|--------|-------------|
| **Engine Initialization Time** | `~9.28 seconds` | Time to load the PyTorch weights into memory and deserialize the `.pkl` cache. |
| **Average Query Response Time** | `~0.06 seconds` | Time it takes to vectorize a user query and calculate cosine similarity across 1,176 vectors. Extremely fast! |
| **Peak Memory Usage (RAM)** | `283.19 MB` | Total RAM footprint during startup, heavily dominated by the `all-MiniLM-L6-v2` PyTorch model. |
| **Knowledge Base File Size** | `0.24 MB` | The consolidated, cleaned JSON file. |
| **Embeddings Cache Size** | `1.86 MB` | The localized `.pkl` file holding the pre-calculated multi-dimensional tensors. |
| **Total Raw Dataset Size** | `0.30 MB` | The sum of the original unstructured raw datasets. |

## 2. Performance Analysis

The current architecture is incredibly efficient for a localized AI application. 
- **Blazing Fast Responses:** Achieving a `0.06s` response time means the bot feels completely instantaneous to the user. This speed is achieved because we use pre-computed `.pkl` vectors rather than re-computing embeddings for the entire dataset on every query.
- **Low Memory Footprint:** At roughly `283 MB` of peak RAM, this application can comfortably run on virtually any free-tier cloud host (like Streamlit Community Cloud or Render's 512MB tier), provided PyTorch is constrained to CPU execution.
- **Efficient Storage:** The entire "brain" of the chatbot (knowledge base + vector cache) takes up barely `2 MB` on the hard drive. 

## 3. Recommendations for Future Scaling

While the current setup is highly optimized for its current size, scaling to a much larger user base or a massive dataset (e.g., >50,000 entries) will require structural upgrades:

### A. Vector Database Migration (Memory Constraint)
Currently, we load the entire `.pkl` cache and `knowledge_base.json` into Python's active memory at startup. If the dataset grows significantly, this array will consume gigabytes of RAM and crash standard servers.
- **Recommendation:** Migrate from local `.pkl` files to a dedicated Vector Database like **ChromaDB**, **Qdrant**, or **FAISS**. These databases use specialized hierarchical indexing (HNSW) to search millions of vectors in milliseconds without loading the entire array into RAM.

### B. Cold Start Optimizations (Compute Constraint)
Loading the `sentence-transformers` model takes ~9 seconds. In a serverless environment (like AWS Lambda), a 9-second "cold start" for a user is a terrible UX.
- **Recommendation:** If migrating to a serverless architecture, decouple the embedding model. Host the embedding generator on a dedicated persistent API (or swap to a fast API like OpenAI/Cohere), and have the Streamlit UI simply forward the prompt to the API rather than calculating vectors locally.

### C. Telemetry Persistence (Storage Constraint)
As noted in the deployment audit, Docker containers and Cloud environments use **ephemeral file systems**, meaning they wipe their hard drives on restart.
- **Recommendation:** For true production telemetry, immediately migrate `chat_logger.py` and `feedback_manager.py` to write to a persistent NoSQL database like **MongoDB**, **Firebase**, or **Supabase** so your chat history is permanently retained.
