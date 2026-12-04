import os
from dotenv import load_dotenv
from groq import Groq


load_dotenv()

client = Groq(api_key=os.getenv('GROQ_API_KEY'))

system_prompt = "You are a analysis agent. Answer in 30 words"

def _create_message(role,content):
    return {'role':role, 'content':content}

messages = [
    _create_message('system',system_prompt),
    _create_message('user', 'The charger stopped working after two days of buying.'),
    _create_message('assistant','Sorry hardware failed early!'),
    _create_message('user', 'Brilliant, wifi droped right as I clickeed submit button'),
    _create_message('assistant','Sarcastic connection complaint'),
    _create_message('user', 'The screen brightness is decent for indoor coding.'),
    _create_message('assistant','Average display quality'),
    _create_message('user','Oh greah, my laptop battery dies right in middle of my interview. Truly an amazing experience.'),
]

response = client.chat.completions.create(model='openai/gpt-oss-120b', messages=messages, temperature=0.5)

print(response.choices[0].message.content)