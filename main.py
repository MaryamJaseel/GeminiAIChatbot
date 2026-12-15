import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

#load environment variables 
load_dotenv()

#store conversation histories
store={}

#Retrieve or create conversation history
def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id]=InMemoryChatMessageHistory()
    return store[session_id]

def main():
    #Retrieve API key securely
    api_key=os.getenv("GOOGLE_API_KEY")

    if not api_key:
        print("Error:Gemini API key not found.")
        print("Please configure your .env file")
        return

    try:
        #Initialise Gemini model
        llm= ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", google_api_key=api_key, temperature=0.7, max_output_tokens=1024)

        #create a prompt template with conversation history
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are a helpful AI assistant. Use the conversation history to understand follow-up questions."),
            MessagesPlaceholder(variable_name="history"),
            ("human", "{question}")
        ])

        # create the conversation chain
        chain=prompt | llm

        # Add conversation memory
        chatbot= RunnableWithMessageHistory(chain, get_session_history, input_messages_key="question", history_messages_key="history")

        # Unique session ID for this CLI conversation
        session_id = "cli-session"

        print("\n==== Gemini AI Chatbot ====")
        print("Conversation memory enabled!")
        print("Type 'exit' to quit.\n")

        while True:

            # Accept user input
            user_input = input("\nEnter your prompt: ")

            # Check for empty input
            if not user_input.strip():
                print("Error: Prompt cannot be empty.")
                continue

            # Exit condition
            if user_input.lower().strip() == "exit":
                print("\nExiting Chatbot. Goodbye!")
                break

            try:
                # Send input along with conversation history
                response = chatbot.invoke(
                    {"question": user_input},
                    config={
                        "configurable": {
                            "session_id": session_id
                        }
                    }
                )

                # Display AI response
                print("\nAI response:")

                if isinstance(response.content, list):
                    for block in response.content:
                        if isinstance(block, dict) and block.get("type") == "text":
                            print(block.get("text", ""))
                else:
                    print(response.content)

            except Exception as e:
                print("\nAPI Error:", str(e))
                print(
                    "Please check your API key, internet connection, "
                    "model availability and API usage limits."
                )

    except Exception as e:
        print("\nInitialization Error:", str(e))


if __name__ == "__main__":
    main()
