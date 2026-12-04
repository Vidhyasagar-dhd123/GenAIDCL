import os
from dotenv import load_dotenv
from groq import Groq


load_dotenv()

client = Groq(api_key=os.getenv('GROQ_API_KEY'))

system_prompt = "You are an agent"

def _create_message(role,content):
    return {'role':role, 'content':content}

messages = [
    _create_message('system',system_prompt),
    _create_message('user', 'John from CSE 3rd year wants to build a project on AI chatbot'),
    _create_message('assistant','JOHN | CSE | 3rd Year | AI Chatbot'),
    _create_message('user', 'John from ECE 4th year wants to build a project on Face Detection System'),
    _create_message('assistant','JOHN | ECE | 4th Year | Face Detection System'),
    _create_message('user', 'John from ISE 3rd year wants to build a project using CNN'),
]

response = client.chat.completions.create(model='openai/gpt-oss-120b', messages=messages, temperature=0.5)

print(response.choices[0].message.content)