import os
import json
from dotenv import load_dotenv
from pydantic import BaseModel
from google import genai
from google.genai import types

load_dotenv()
client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL_NAME="gemini-3.5-flash"

# Define the output schema
class JobDetails(BaseModel):
    job_title: str
    comapny: str
    location: str
    required_skills: list[str]
    experience_year: int
    is_remote: bool
    salary_range:str

def extract_job_info(raw_text):
    """Extract structured  job data from instructured text"""
    try:
        response=client.models.generate_content(
            model=MODEL_NAME,
            contents=f"extract the job details from this posting:\n\n{raw_text}",
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=JobDetails,
                temperature=0.1
                
            
                )
            )
        return json.loads(response.text)
    except Exception as e:
        print(f"[Error]Extraction failed:{e}")
        return None

if __name__=="__main__":
    sample_post="""
        we are hiring a junior Ai Engineer at StreamInfotech Labs!
        This is  a fully remote role based out of bengluru.
        You need at leaat 1 year of experience with Python,Git,REST API amnd LLms
        If salarry information is missing then return 'Not specified'
    """

print("===Extacting Structured Job data===\n")

job_data=extract_job_info(sample_post)

if job_data:
    print(json.dumps(job_data,indent=2))
    with open("extract_job.json","w")as f:
        json.dump(job_data,f,indent=2)
        print("\n saved to extracted_job.json")



    
