import os 
from dotenv import load_dotenv
from google import genai
from google.genai import types
from chat_utils import clean_input,format_message,load_history,save_history

load_dotenv()
API_KEY=os.getenv("GEMINI_API_KEY")


if  not API_KEY:
    raise ValueError("GEMINI_API_KEY not found check your.env file!")

client=genai.Client(api_key=API_KEY)
MODEL_NAME="gemini-3.5-flash"
HISTORY_FILE="chat_history.json"

def create_chat_session(system_prompt):
    return client.chats.create(
        model=MODEL_NAME,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.5
        )
    )

def run_streaming_assistant():
    print("===Streaming AI assistant(Real-Time + Memory)=== ")
    persona=clean_input(input("choose AI persona(press enter for default python tutor):"))

    if not persona:
        persona="You are a helpful,consice python and AI tutor."

        chat_session=create_chat_session(persona)
        chat_history= load_history(HISTORY_FILE)
        print("\n Ready!Type /clear to reset memory. /exit to quit \n")

        while True:
            user_input=clean_input(input("YOU:"))
            if not user_input:
                continue

            command=user_input.lower()

            if command=="/exit":
                print("AI:session saved Goodbye!")
                break
            elif command =="/clear":
                chat_history=[]
                save_history(HISTORY_FILE,chat_history)
                chat_session=create_chat_session(persona)
                print("AI Memory and history cleared .\n")
                continue

            #stream the response chunk-by-chunk
            print("Ai:",end=" ",flush=True)
            full_reply=""

            try:
                for chunk in chat_session.send_message_stream(user_input):
                    if chunk.text:
                        print(chunk.text,end="",flush=True)
                        full_reply=""
                    print("\n") #move to a fresh line after streaming finishes
            except Exception as e:
                full_reply=f"[API ERROR]{e}"
                print(f"\n {full_reply}\n")\

            #save the complete assembled reply to json
            chat_history.append(format_message("user",user_input))
            chat_history.append(format_message("assistant",full_reply.strip()))
            save_history(HISTORY_FILE,chat_history)

if __name__== "__main__":
    run_streaming_assistant()

