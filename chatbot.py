from groq import Groq
from prompt import SYSTEM_PROMPT
from data import DOCTOR_RECOMMENDATIONS
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def get_chatbot_response(user_message):

    message = user_message.lower()

    doctor = None

    for keyword, specialist in DOCTOR_RECOMMENDATIONS.items():
        if keyword in message:
            doctor = specialist
            break

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_message}
            ],
            temperature=0.5,
            max_tokens=300
        )

        reply = response.choices[0].message.content

        if doctor:
            reply += f"\n\nRecommended Specialist: {doctor}"

        return reply

    except Exception as e:
        return f"Error: {e}"