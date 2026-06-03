# Release v1.0.0: The Software Testing Assistant 🚀

We are thrilled to announce the v1.0.0 stable release of the **Software Testing QA Chatbot**! 

This release marks the culmination of migrating from a raw JSON dataset of 1,170+ entries into a fully interactive, production-ready AI application. The chatbot was explicitly designed to operate offline to maximize data privacy and eliminate recurring third-party API costs.

## What's New? 🌟
- **Semantic Search Engine**: The core backend logic is now powered by the `all-MiniLM-L6-v2` vector embedding model, enabling the bot to understand context far beyond simple keyword matching.
- **Professional Web UI**: A complete Streamlit frontend featuring simulated typing effects, dynamic confidence score badges, and a custom dark mode theme.
- **Analytics & Knowledge Dashboards**: Two dedicated admin pages allowing you to audit the "brain" of the chatbot and monitor its live performance metrics.
- **Interactive Feedback Loop**: Users can now rate responses with a single click, immediately logging the telemetry.
- **Data Exporting**: Download your chat session instantly in CSV or JSON formats for external reporting!

## Engineering Highlights 🛠️
- **96% Code Coverage**: The backend retrieval engine is rigorously tested via `pytest`.
- **Zero Hallucinations**: We enforced strict algorithmic confidence boundaries. If a user asks a question completely unrelated to Software Testing, the engine will safely reject the prompt.
- **Production Observability**: Built-in rotating logs and defensive `try-except` wrappers ensure you can monitor app crashes safely without taking down the UI.

## Deployment Ready ☁️
This release has been explicitly architected for seamless deployment to **Streamlit Community Cloud**, utilizing dynamic path resolution to prevent `FileNotFoundError` crashes on container boot.

Thank you for your support, and happy testing! 🧪
