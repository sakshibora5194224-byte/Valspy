# openai_client.py - minimal OpenAI client wrapper (needs OPENAI_API_KEY)
import os
try:
    import openai
except Exception as e:
    openai = None

def ask_openai(prompt):
    key = os.environ.get('OPENAI_API_KEY')
    if not key or openai is None:
        print('OpenAI not configured or library not installed.')
        return None
    openai.api_key = key
    try:
        r = openai.ChatCompletion.create(model='gpt-4o-mini', messages=[{'role':'user','content':prompt}], max_tokens=150)
        return r.choices[0].message.content.strip()
    except Exception as e:
        print('OpenAI request failed:', e)
        return None
