# Streamlit Cloud Deployment Guide

This document outlines the exact steps to successfully deploy the Software Testing Chatbot to Streamlit Community Cloud, along with troubleshooting steps for common cloud environments.

## Deployment Steps

1. **Push to GitHub**
   Ensure your entire `chatbot` directory is pushed to a public or private GitHub repository.
   Make sure you do **not** upload your virtual environment (`venv/`) by keeping it inside your `.gitignore`.
   Ensure `requirements.txt` is at the root of the project.

2. **Connect to Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io/) and log in with your GitHub account.
   - Click **"New app"**.
   - Select the repository containing your chatbot.
   - **Branch**: `main` (or whichever branch you pushed to).
   - **Main file path**: `app.py`.

3. **Deploy!**
   Click **"Deploy"**. Streamlit will spin up a container, automatically read your `requirements.txt`, install the `sentence-transformers` models, and launch your application.

---

## Technical Safeguards Built Into the App
The codebase has been specifically hardened for cloud deployments:
* **Dynamic Path Resolution**: `os.path.abspath(__file__)` is used universally. This guarantees that `knowledge_base.json` and logs will always be found, regardless of where Streamlit Cloud executes the script.
* **Auto-Creating Directories**: The logger and feedback managers automatically verify and generate `data/chat_logs/` and `logs/` folders if they don't exist in the fresh cloud container.
* **Singleton Caching**: `@st.cache_resource` ensures that the heavy `all-MiniLM-L6-v2` model is only loaded into the server's RAM exactly *once* per startup, rather than every time a user connects.

---

## Troubleshooting Guide & Common Errors

### 1. `ModuleNotFoundError: No module named 'src'`
**Cause**: The cloud container is running from a different working directory than the project root.
**Fix**: This shouldn't happen anymore due to our dynamic pathing, but if you migrate to Docker, ensure your `WORKDIR` is set explicitly to `/app` (or where the project lives).

### 2. `FileNotFoundError: Knowledge base not found`
**Cause**: The `data/knowledge_base.json` file wasn't pushed to GitHub.
**Fix**: Ensure your `.gitignore` isn't accidentally blocking `.json` files. The app needs the knowledge base to function.

### 3. Server Runs Out of Memory (OOM Kill)
**Cause**: `sentence-transformers` automatically downloads PyTorch under the hood. While our specific model is lightweight, the PyTorch dependency itself can overwhelm free-tier memory constraints (like Render's 512MB RAM limit).
**Fix**: If deploying on Heroku or Render, you must instruct `pip` to install the CPU-only version of PyTorch to save RAM and storage. 
You can do this by modifying `requirements.txt` or providing a `packages.txt` depending on your host.

### 4. Chat Logs Disappearing
**Cause**: Streamlit Community Cloud (and Docker/Heroku) utilizes **ephemeral storage**. Whenever the app goes to sleep and wakes back up, the local filesystem is reset to the state of the GitHub repository.
**Fix**: Any user feedback or chat logs written to `data/chat_logs/` or `data/feedback.json` during runtime will be lost upon restart. If you want persistent history in production, you must migrate those specific `FeedbackManager` and `ChatLogger` write functions to a persistent database like AWS S3, PostgreSQL, or Firebase.
