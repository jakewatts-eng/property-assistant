from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

reply = client.interactions.create(
    model = "gemini-3.5-flash",
    input = "In one sentence, why do buyers like flats" \
    "near universities",
    store = False,

)

print(reply.output_text)