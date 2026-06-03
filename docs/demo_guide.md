# Software Testing Assistant - Demo & Portfolio Guide

This guide is designed to help you capture the best possible visual assets and articulate the technical depth of your Chatbot application for a professional GitHub README or portfolio presentation.

## 1. Screenshots to Capture
To build an engaging README, take the following screenshots (using a dark mode theme if possible, as it looks highly professional):

1. **The Main Chat Interface**: Capture a conversation showing a technical QA question, the bot's formatted answer, and the styling of the **Confidence Score Badge**.
2. **The Feedback Loop**: Capture a shot showing the interactive **👍 Helpful / 👎 Not Helpful** buttons beneath a bot response.
3. **The Analytics Dashboard**: Navigate to the `Analytics` page via the sidebar and screenshot the metrics row, highlighting the feedback progress bar.
4. **The Knowledge Base Viewer**: Navigate to the `Knowledge Base` page, type a term like *"Selenium"* in the search bar, and screenshot the filtered, interactive Pandas data table.
5. **Export Utilities**: Capture the left sidebar clearly showing the "Download JSON" and "Download CSV" buttons to highlight data portability.

## 2. Features Demonstrated
When writing your README or explaining the project in an interview, explicitly highlight these core features you've successfully built:

* **Local RAG Architecture**: Implemented offline semantic search utilizing `sentence-transformers` (`all-MiniLM-L6-v2`) without relying on expensive or rate-limited third-party APIs (like OpenAI).
* **Strict Confidence Thresholding**: Engineered dynamic logic that prevents AI hallucinations by rejecting low-confidence queries (< 50%) and explicitly warning users of uncertainty for medium-confidence matches (50% - 70%).
* **Multi-Page Web UI**: Built a responsive, multi-page Streamlit application featuring custom HTML headers, dark-mode CSS overrides, and simulated typing effects.
* **Data Persistence & Telemetry**: Engineered automated session logging and feedback capturing, writing interaction telemetry directly to local JSON logs.
* **Production Error Handling**: Implemented centralized logging using Python's `RotatingFileHandler` alongside defensive `try-except` wrappers to prevent fatal application crashes.

## 3. Recommended Demo Workflow
If you are doing a live screen-share interview or recording a GIF/video for LinkedIn, follow this exact flow to show off the app's full lifecycle:

1. **Launch**: Start the app and point out the custom header and clean, centered UI.
2. **Ask a Valid Question**: Type *"What is Regression Testing?"* -> Wait for the streaming response -> Point out the high **Confidence Badge**.
3. **Submit Feedback**: Click the **👍 Helpful** button to show the interactive toast notification and prove interactivity.
4. **Trigger the Safety Fallback**: Type *"How do I bake a cake?"* -> Show how the AI smartly rejects the off-topic prompt due to your threshold logic, proving it doesn't hallucinate.
5. **Export Data**: Open the sidebar and click **Download CSV** to demonstrate data portability.
6. **Show Observability**: Switch to the `Analytics` page to show the aggregated metrics updating in real-time based on your recent feedback vote.
7. **Audit the Brain**: Switch to the `Knowledge Base` page, search for *"API"*, and show the instantaneous Dataframe filtering.

## 4. Key Highlights for Recruiters
Recruiters and engineering managers look for complete, robust software lifecycles. Use these talking points to stand out:

* 💡 **"I built it offline-first."** By utilizing local `.pkl` vector caching and vectorized `scikit-learn` cosine similarity, the app costs $0 to run, is blazingly fast, and protects user data privacy.
* 🧹 **"I focused on Data Quality first."** Emphasize that you merged, cleaned, and deduplicated over 1,170+ JSON records to create a pristine knowledge base before you ever touched the UI.
* 🧪 **"I built a rigorous testing suite."** Explicitly mention that the core semantic engine is backed by `pytest` with **96% Code Coverage**, proving you write production-grade, maintainable code.
* 📊 **"I implemented Observability."** Highlight the backend logging system (`chatbot.log`) and the frontend Analytics dashboard, proving you understand how to monitor, debug, and scale applications in a production environment.
