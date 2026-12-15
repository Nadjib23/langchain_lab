import os
from groq import Groq


from dotenv import load_dotenv

load_dotenv()

def chat(query):
    client = Groq(
        api_key=os.environ.get("GROQ_API_KEY"),
    )

    chat_completion = client.chat.completions.create(
        messages=history,
        model="openai/gpt-oss-20b",
    )

    return chat_completion.choices[0].message.content



history = list()
history.append(
    {
        'role' : 'system',
        'content': 'answer only using JSON file'
    }
)

while(True):
    query = input('Ask something : ')

    history.append(
        {
            'role': 'user',
            'content': query
        }
    )
    if query.lower() == '/bye':
        print('AI : bye bye')
        break
    answer = chat(history)
    history.append(
        {
            'role': 'assistant',
            'content': answer
        }
    )
    print('AI: ', answer)
    print('\n\n')