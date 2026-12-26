from dotenv import load_dotenv
from google import genai
import os
load_dotenv()

api_key=os.getenv("GEMINI_KEY")
if not api_key:
    print("Please enter api key first")

client=genai.Client(api_key=api_key)
prompt=input("Please enter your request message : ")
reponse=client.models.generate_content(model="gemini-3.5-flash-lite",contents=prompt)
print("Your response : \n",reponse.text)
