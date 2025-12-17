"""
Mistral AI Bot - A simple chatbot using the Mistral AI API
"""
import os
from mistralai import Mistral

# Initialize the Mistral client with your API key
api_key = os.getenv("MISTRAL_API_KEY", "2Vz3xykiKlknqt3M6A0Ar8VLsS0eJrne")
client = Mistral(api_key=api_key)

def chat_with_mistral(user_message: str, conversation_history: list = None) -> str:
    """
    Send a message to Mistral AI and get a response.
    
    Args:
        user_message: The user's message
        conversation_history: List of previous messages in the conversation
        
    Returns:
        The bot's response
    """
    if conversation_history is None:
        conversation_history = []
    
    # Add the new user message to history
    conversation_history.append({
        "role": "user",
        "content": user_message
    })
    
    # Call the Mistral API
    response = client.chat.complete(
        model="mistral-large-latest",
        messages=conversation_history
    )
    
    # Extract the response
    bot_response = response.choices[0].message.content
    
    # Add bot response to history
    conversation_history.append({
        "role": "assistant",
        "content": bot_response
    })
    
    return bot_response, conversation_history


def main():
    """Main function to run the chatbot."""
    print("=" * 60)
    print("Mistral AI Bot")
    print("=" * 60)
    print("Type 'exit' or 'quit' to end the conversation")
    print("Type 'clear' to reset the conversation history")
    print("=" * 60)
    
    conversation_history = []
    
    while True:
        try:
            user_input = input("\nYou: ").strip()
            
            if not user_input:
                continue
                
            if user_input.lower() in ['exit', 'quit']:
                print("\nGoodbye!")
                break
                
            if user_input.lower() == 'clear':
                conversation_history = []
                print("Conversation history cleared.")
                continue
            
            print("\nBot: ", end="", flush=True)
            response, conversation_history = chat_with_mistral(user_input, conversation_history)
            print(response)
            
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"\nError: {str(e)}")
            print("Please check your API key and try again.")


if __name__ == "__main__":
    main()
