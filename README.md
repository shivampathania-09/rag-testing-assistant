# 🧪 Software Testing QA Chatbot

A highly robust, offline-capable AI Chatbot designed specifically to assist Software QA Engineers. This application utilizes a custom Retrieval-Augmented Generation (RAG) architecture powered by localized vector embeddings, ensuring zero API costs, full data privacy, and millisecond response times.

---

## 📖 Project Description

This project was built from the ground up, starting with a custom curated dataset of over 1,170+ Software Testing, Selenium, API, and Agile QA questions. The application is entirely self-hosted. Instead of relying on expensive third-party LLMs like OpenAI, the core engine leverages `sentence-transformers` to map user queries into a high-dimensional vector space, retrieving highly accurate, context-aware answers using optimized cosine similarity algorithms.

It features strict confidence thresholding to prevent AI hallucinations, an interactive Streamlit UI, an Admin Analytics dashboard, and automated telemetry logging.

---

## ✨ Features

- **Offline Semantic Search**: Powered entirely by a local `all-MiniLM-L6-v2` vector model.
- **Strict Confidence Logic**: The AI dynamically warns you of uncertainty or safely rejects off-topic prompts to prevent hallucinated answers.
- **Interactive Multi-Page Web UI**: A professional Streamlit frontend featuring simulated typing effects, dark-mode CSS, and feedback buttons.
- **Admin Knowledge Base & Analytics**: Built-in interactive dashboards to monitor user interactions, measure accuracy metrics, and audit the raw JSON dataset.
- **Production Observability**: Integrated `RotatingFileHandler` system that comprehensively logs telemetry, engine status, and runtime errors to disk.
- **Data Portability**: Instantly export your entire conversation history as raw JSON or a formatted CSV.

---

## 🛠️ Technology Stack

- **Frontend**: Streamlit, HTML/CSS
- **Backend Engine**: Python
- **Machine Learning**: `sentence-transformers`, `scikit-learn`, `numpy`
- **Data Handling**: `pandas`, JSON
- **Testing**: `pytest`, `pytest-cov` (96% Coverage)

---

## 🏗️ Architecture Diagram

```mermaid
graph TD
    A[User UI / Streamlit] -->|Query| B(Chatbot Engine)
    B -->|Encodes Text| C[SentenceTransformer]
    C -->|Returns Vector| B
    B -->|Cosine Similarity| D[(Local Vector Cache .pkl)]
    D -->|Best Match & Score| B
    B -->|Score > 70%?| E{Confidence Check}
    E -->|High Confidence| F[Return Answer to UI]
    E -->|Low Confidence| G[Return Fallback Message]
    
    A -->|Thumbs Up/Down| H[Feedback Manager]
    H --> I[(feedback.json)]
    
    B --> J[Logger]
    J --> K[(chatbot.log)]
```

---

## 📸 Screenshots

*(Replace these placeholders with actual screenshots of your application)*

| Main Chat Interface | Analytics Dashboard |
| :---: | :---: |
| ![Chat Interface Placeholder](https://via.placeholder.com/400x250?text=Chat+Interface+Here) | ![Analytics Placeholder](https://via.placeholder.com/400x250?text=Analytics+Dashboard+Here) |
| *Simulated typing, confidence badges, and dark mode UI.* | *Real-time telemetry and user feedback metrics.* |

---

## ⚙️ Installation Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/software-testing-chatbot.git
   cd software-testing-chatbot
   ```

2. **Create a Virtual Environment**
   ```bash
   python -m venv venv
   
   # On Windows use:
   venv\Scripts\activate
   # On Mac/Linux use:
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: The `sentence-transformers` library will automatically download the necessary NLP models on the first run, which may take a minute).*

---

## 🚀 Running Locally

To start the Streamlit web application, run the following command in the root of the project:

```bash
streamlit run app.py
```

The application will launch in your default web browser at `http://localhost:8501`.

---

## ☁️ Deployment Instructions

This application is fully optimized for **Streamlit Community Cloud**.

1. Push this repository to GitHub.
2. Navigate to [share.streamlit.io](https://share.streamlit.io/).
3. Click **New app** and connect your repository.
4. Set the main file path to `app.py`.
5. Click **Deploy**.

*Note on Ephemeral Storage: If deploying to Heroku, Docker, or Streamlit Cloud, local JSON writes (like `chat_logs/`) will reset upon server restart. For persistent cloud logging, migrate the `chat_logger.py` to an external database like PostgreSQL.*

---

## 🔮 Future Improvements

- **LLM Synthesis**: Integrate a local LLaMA model to dynamically synthesize and summarize the retrieved knowledge base answers instead of returning hardcoded text.
- **Vector Database**: Migrate the `.pkl` cache to ChromaDB or FAISS to support scaling the knowledge base to millions of rows.
- **Conversational Memory**: Implement context-awareness to allow users to ask follow-up questions referencing past messages.
- **Admin GUI Updates**: Allow admins to add, edit, or delete Q&A pairs directly from the Streamlit UI rather than editing raw JSON files.

---
*Developed by Antigravity*
