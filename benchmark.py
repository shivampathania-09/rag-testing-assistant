import time
import os
import tracemalloc
import sys

# Start memory tracking
tracemalloc.start()

print("--- Starting Benchmark ---")

# Measure Startup Time
start_time = time.time()
from src.chatbot_engine import ChatbotEngine, KNOWLEDGE_BASE_PATH, EMBEDDINGS_CACHE_PATH
engine_init_start = time.time()
engine = ChatbotEngine()
engine_init_time = time.time() - engine_init_start
total_startup_time = time.time() - start_time

print(f"Total Startup Time (including imports): {total_startup_time:.4f} seconds")
print(f"Engine Init Time (Embedding Load): {engine_init_time:.4f} seconds")

# Measure Memory Usage
current, peak = tracemalloc.get_traced_memory()
print(f"Current Memory Usage: {current / 10**6:.2f} MB")
print(f"Peak Memory Usage (Startup): {peak / 10**6:.2f} MB")
tracemalloc.stop()

# Measure Average Response Time
queries = [
    "What is regression testing?",
    "How do I locate an element by XPath in Selenium?",
    "Explain Agile methodology.",
    "What is a bug lifecycle?",
    "What is the difference between QA and QC?"
]

response_times = []
for q in queries:
    t0 = time.time()
    _ = engine.find_best_match(q)
    t1 = time.time()
    response_times.append(t1 - t0)

avg_response = sum(response_times) / len(response_times)
print(f"Average Response Time: {avg_response:.4f} seconds")

# File Sizes
kb_size = os.path.getsize(KNOWLEDGE_BASE_PATH) / 10**6 if os.path.exists(KNOWLEDGE_BASE_PATH) else 0
emb_size = os.path.getsize(EMBEDDINGS_CACHE_PATH) / 10**6 if os.path.exists(EMBEDDINGS_CACHE_PATH) else 0

print(f"Knowledge Base File Size: {kb_size:.2f} MB")
print(f"Embeddings Cache Size: {emb_size:.2f} MB")

# Original dataset sizes
dataset_size = os.path.getsize(os.path.join("data", "dataset.json")) / 10**6 if os.path.exists(os.path.join("data", "dataset.json")) else 0
dataset_enhanced_size = os.path.getsize(os.path.join("data", "dataset_enhanced.json")) / 10**6 if os.path.exists(os.path.join("data", "dataset_enhanced.json")) else 0
interview_dataset_size = os.path.getsize(os.path.join("data", "interview_dataset.json")) / 10**6 if os.path.exists(os.path.join("data", "interview_dataset.json")) else 0
total_raw_dataset_size = dataset_size + dataset_enhanced_size + interview_dataset_size

print(f"Total Raw Dataset Size: {total_raw_dataset_size:.2f} MB")
