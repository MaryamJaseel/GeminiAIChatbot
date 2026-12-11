import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

#load environment variables from .env
load_dotenv()

def main():
    #Retrieve API key securely
    api_key=os.getenv("GOOGLE_API_KEY")

    if not api_key:
        print("Error:Gemini API key not found.")
        print("Please configure your .env file")
        return
    try:
        #Initialize Gemini model
        llm=ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", google_api_key=api_key, temperature=0.7, max_output_tokens=1024)
        print("\n====GeminiAIchatbot====")
        while True:
            #Accept input from user 
            prompt= input("\nEnter your prompt(or type 'exit'):")
            #Checkfor empty input
            if not prompt.strip():
                print("Error: Prompt cannot be empty.")
                continue
            #Exit condition
            if prompt.lower().strip()=="exit":
                print("Exiting Chatbot.Goodbye!")
                break
            try:
                #send prompt to Gemini through LangChain
                response=llm.invoke(prompt)
                #Display generated response
                print("\n AI response")
                if isinstance(response.content, list):
                    for block in response.content:
                        if block.get("type")=="text":
                            print(block.get("text",""))
                else:
                    print(response.content)

            except Exception as e:
                print("\nAPI Error:", str(e))
                print("Please check your API key, internet connection, model availability and API usage limits.")

    except Exception as e:
        print("\nInitialization Error:", str(e))

if __name__=="__main__":
    main()