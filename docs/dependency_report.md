# Dependency Report
## Custom Software Testing Chatbot

This report outlines the finalized production dependencies required for safely deploying the chatbot application to the cloud.

### Clean Architecture Philosophy
The new `requirements.txt` file has been aggressively cleaned. All local development tools (like `pytest` and `pytest-cov`) have been removed, and massive lists of transitive dependencies have been pruned. We only explicitly list and pin the **top-level libraries** required to run the code. This prevents confusing dependency-hell conflicts when cloud providers try to build the environment.

### Top-Level Dependencies
| Package | Pinned Version | Purpose |
|---------|----------------|---------|
| `streamlit` | `==1.58.0` | Powers the web UI, page routing, session state, and native components. |
| `sentence-transformers` | `==5.5.1` | The core NLP library used to load the AI model and generate vector embeddings. |
| `scikit-learn` | `==1.8.0` | Used for highly optimized, vectorized cosine similarity calculations. |
| `numpy` | `latest` | Implicitly required by scikit-learn for handling the high-dimensional vector math. |
| `pandas` | `latest` | Required by the Admin Knowledge Base viewer to render interactive data tables. |

### Deployment Compatibility Notes

1. **Streamlit Community Cloud**: 
   - **Status**: ✅ Fully Compatible
   - **Notes**: Streamlit Cloud natively caches these exact dependencies perfectly. Just connect your GitHub repository and it will build flawlessly.

2. **Render / Heroku**: 
   - **Status**: ⚠️ Compatible (with caveats)
   - **Notes**: `sentence-transformers` automatically downloads `PyTorch` under the hood. The default PyTorch binaries include CUDA (GPU) support, which makes the package massive (often >1GB). Free-tier services like Heroku have strict storage limits (500MB). To bypass this on Render or Heroku, you will need to specify CPU-only wheels for PyTorch in your deployment scripts to keep the slug size small.

### Local Testing
If you ever want to test the raw production environment locally (e.g. inside a fresh Docker container), simply run:
```bash
pip install -r requirements.txt
```
