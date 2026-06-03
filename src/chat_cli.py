import sys
import os

# Ensure the root 'chatbot' directory is in the Python path for relative imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.chatbot_engine import ChatbotEngine

def main():
    print("==================================================")
    print("      🤖 Software Testing & QA Chatbot CLI      ")
    print("==================================================")
    print("Type 'exit' or 'quit' to end the conversation.\n")
    
    print("Loading AI engine...")
    try:
        # This will load the knowledge base and embeddings (from cache if available)
        engine = ChatbotEngine()
    except Exception as e:
        print(f"\n[Error] Failed to load chatbot engine: {e}")
        return

    print("\n✅ Engine loaded successfully! I am ready to answer your questions.")
    print("--------------------------------------------------")

    while True:
        try:
            user_input = input("\nYou: ").strip()
            
            # Check for exit commands
            if user_input.lower() in ['exit', 'quit']:
                print("\nBot: Goodbye! Have a great day testing!")
                break
                
            # Ignore empty inputs
            if not user_input:
                continue
                
            # Query the engine
            result = engine.find_best_match(user_input, low_threshold=0.30, high_threshold=0.70)
            
            # Extract response elements
            answer = result['answer']
            score = result['similarity_score']
            
            # Convert decimal score to percentage format
            confidence_pct = round(score * 100)
            
            # Display response matching the requested format
            print("\nBot:")
            print(answer)
            
            # Only display confidence if it found a valid match (score > threshold)
            if result['matched_question']:
                print(f"\nConfidence: {confidence_pct}%")
            
        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\n\nBot: Goodbye! Have a great day testing!")
            break
        except Exception as e:
            print(f"\nBot: An error occurred while processing your request: {e}")

if __name__ == "__main__":
    main()
