from dotenv import load_dotenv
import os

load_dotenv()

print("OPENAI:", os.getenv("OPENAI_API_KEY"))
print("ELEVEN:", os.getenv("ELEVENLABS_API_KEY"))