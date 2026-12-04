# `Dhee Coding Lab` GenAI classes by *Vivek Sir*
```python
#first load the env
import os
from dotenv import load_dotenv

#import Groq
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv('GROQ_API_KEY'))

respone = client.chat.completions.create(
    model = "openai/gpt-oss-120B",
    messages = [
        {'role':"user", 'content':user_prompt}
    ],
    temperature = 0.5
)

print(response.choices[0].message.content)

```