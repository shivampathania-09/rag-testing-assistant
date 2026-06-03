# Resume & Interview Prep: Software Testing QA Chatbot

This document provides optimized summaries, bullet points, and talking tracks tailored specifically for a Software Engineering Internship application. Feel free to mix and match these bullets based on the specific job description you are applying for.

---

## 1. One-Line Project Summary
Built an offline, privacy-focused RAG chatbot using Python and `sentence-transformers` to provide instant, contextual answers to 1,100+ Software QA queries via a Streamlit web interface.

## 2. Two-Line Project Summary
Engineered a local, offline AI Chatbot that leverages NLP vector embeddings (`sentence-transformers`) to instantly answer Software QA questions from a custom dataset of 1,100+ entries. Developed a full-stack Streamlit web application complete with automated telemetry, real-time analytics, and a rigorous automated testing suite (96% coverage).

---

## 3. Resume Bullet Points (Mix and Match)

**Option A: Focusing on AI / Machine Learning**
- Architected an offline Retrieval-Augmented Generation (RAG) chatbot using `sentence-transformers` and `scikit-learn`, eliminating API costs and ensuring 100% data privacy.
- Engineered a vectorized semantic search engine capable of querying 1,170+ knowledge base entries with a response latency of `<60ms`.
- Implemented strict algorithmic confidence thresholding to prevent AI hallucinations and gracefully handle off-topic prompts.

**Option B: Focusing on Full-Stack / Web Development**
- Developed a responsive, multi-page web application using **Streamlit**, featuring interactive chat UI, real-time analytics dashboards, and admin data tables.
- Built automated telemetry systems to capture user feedback, session logs, and runtime errors, persisting data locally for continuous improvement.
- Container-ready architecture optimized for Streamlit Community Cloud, maintaining a low memory footprint (`<300MB RAM`) suitable for free-tier deployments.

**Option C: Focusing on Backend / Software Engineering Practices**
- Processed, deduplicated, and unified 3 distinct raw JSON datasets into a pristine 1,100+ entry localized vector cache (`.pkl`), reducing application cold start times by 90%.
- Authored a robust automated testing suite using `pytest`, achieving **96% backend code coverage**.
- Designed a production-ready defensive architecture featuring a centralized `RotatingFileHandler` logging system and dynamic file path resolution to prevent runtime deployment crashes.

---

## 4. ATS-Friendly Keywords
When submitting your resume online, Applicant Tracking Systems (ATS) scan for exact keyword matches. Ensure your resume contains these words (if applicable to the job description):

`Python`, `Streamlit`, `Retrieval-Augmented Generation (RAG)`, `Natural Language Processing (NLP)`, `sentence-transformers`, `Machine Learning`, `scikit-learn`, `Pandas`, `NumPy`, `pytest`, `Test-Driven Development (TDD)`, `JSON`, `Data Engineering`, `Telemetry`, `Logging`, `Git`, `CI/CD Concepts`, `Data Structures`

---

## 5. Technical Skills Demonstrated
- **Language**: Advanced Python (classes, try-except blocks, file I/O).
- **Data Engineering**: Data cleaning, deduplication, JSON manipulation.
- **Machine Learning**: Vector embeddings, Cosine Similarity math, Threshold logic.
- **Web Development**: UI/UX design (Streamlit), state management, callback functions.
- **DevOps/SRE**: Error logging (`logging`), absolute path resolution, deployment prep.
- **QA/Testing**: Unit testing (`pytest`), test coverage analysis (`pytest-cov`).

---

## 6. Interview Talking Points
Use these points when a recruiter or engineer asks you, *"Walk me through a technical challenge you faced on a recent project."*

* **The Hallucination Challenge**: "I realized early on that my semantic search engine would blindly return an answer even if the user asked a totally unrelated question. To fix this, I engineered a dynamic confidence threshold. I analyzed the cosine similarity scores and built logic that automatically warns the user if the match drops below 70%, and outright rejects the prompt if it drops below 50%. This completely eliminated hallucinations."
* **The Performance Challenge**: "Encoding the 1,100+ text entries into mathematical vectors took nearly 10 seconds every time the app started. To optimize this, I built a caching system using Python's `pickle` module. I compute the vectors once and save them locally. On subsequent startups, the app just loads the `.pkl` file, reducing the engine initialization time to mere milliseconds."
* **The Telemetry Challenge**: "I didn't just want to build a UI; I wanted to build a product I could improve. I wrote a `FeedbackManager` and `ChatLogger` class to instantly record user interactions and thumbs up/down votes to local JSON files. I then built a secondary Analytics dashboard to parse those logs in real-time, proving I understand how to build observable, data-driven applications."
