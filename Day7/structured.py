import os
from dotenv import load_dotenv
from pydantic import BaseModel
from google import genai
from google.genai import types 

load_dotenv()
client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Define the  exact JSON structure you want back
class BookSummary(BaseModel):
    title:str
    author:str
    key_takeaways:list[str]
    difficulty_level:str

# request Structured JSON from gemini
response=client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Summarie the book 'Atomic Habits'",
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=BookSummary
        )
)

#print the raw JSON String
print(response.text)