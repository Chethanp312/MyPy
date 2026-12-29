from dotenv import load_dotenv
import openai
import os

load_dotenv
openai_api_key = os.getenv("API_KEY")

print(openai_api_key)
openai_api_key = openai_api_key
response = openai.completions.create(
    engine = "text-davinci-003",
    propmt = "Say this is a test"
    max_tokens= 5
)

print(response.choice[0].text.strip())