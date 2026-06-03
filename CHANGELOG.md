# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-06-03

### Added
- **Semantic Search Engine**: Integrated `sentence-transformers` and `scikit-learn` to provide highly accurate, offline NLP retrieval.
- **Strict Confidence Logic**: Engineered dynamic thresholding to warn users of uncertain answers and fallback safely on off-topic questions.
- **Streamlit Web UI**: A professional, responsive, dark-mode friendly web interface with custom HTML headers and simulated typing effects.
- **Admin Knowledge Base Viewer**: Searchable, interactive Pandas dataframe to audit the raw dataset directly from the UI.
- **Chat History Logging**: Automated telemetry that records user questions, bot answers, and confidence scores to a unique `.json` file per session.
- **Analytics Dashboard**: Real-time aggregation of interaction volume, average confidence scores, and user feedback percentages.
- **Feedback System**: Interactive thumbs-up/down UI that instantly captures user satisfaction and writes to disk safely.
- **Export Functionality**: One-click sidebar downloads to save conversation histories in JSON and CSV formats.
- **Production Error Handling**: Centralized `RotatingFileHandler` system to capture runtime logs safely and prevent application crashes.
- **Automated Testing Suite**: Implemented `pytest` suite achieving 96% backend code coverage.
