from openai import OpenAI
from dotenv import load_dotenv
import os


load_dotenv()
client = OpenAI()

# https://developers.openai.com/api/reference/resources/responses/methods/create
response = client.responses.create(
    model="gpt-4.1",
    input="Write a small poem about sunrise."
)

print(response.output[0].content[0].text)