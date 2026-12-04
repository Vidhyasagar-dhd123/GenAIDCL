# in order to access the files related to OS
import os
from dotenv import load_dotenv # function load_dotenv
from groq import Groq # class Grok

load_dotenv() # load the properties from .env file

client = Groq(api_key=os.getenv('GROQ_API_KEY'))

user_prompt = "What is python programming language?"

system_prompt = "You are a strict agent that only answers about biology and biochemistry. Do not answer anything else."

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages = [
        {'role':'system', 'content':system_prompt},
        {'role':'user', 'content':user_prompt},
    ],
    temperature=2.0
)

print(response.choices[0].message.content)
