# LLM Caller: Script Writer.
#
# Responsible creating a script (max limit: 120 words) from the points provided by the
# researcher.

from openai import OpenAI
from dotenv import load_dotenv
from typing import List

load_dotenv()
client = OpenAI()

def run_script_writer(points: List[str], previous_script: str = None, feedback: str = None) -> str:
    """
    Calls the LLM to generate a script from the points provided by the researcher.
    :param points: List of points provided by the researcher.
    :return: script content.
    """

    if not points and not (previous_script and feedback):
        raise ValueError("Either points or feedback+previous_script must be provided.")

    input=[
        {
            "role": "system",
            "content": (
                "You are a script writer assistant. "
                "Read the 5 concise, factual bullet points provided in the input and "
                "generate a script. Max word limit for the script is 120 words. "
                "The tone should be engaging and suitable for TikTok/Reels audience (18–35)."),
        }
    ]
    if points:
        formatted = "\n".join(f"{i}. {p}" for i, p in enumerate(points, 1))
        input.append({"role": "user", "content": f"Points: {formatted}",})

    if feedback and previous_script:
        input.append({"role": "assistant", "content": previous_script})
        input.append(
            {
                "role": "user",
                "content": f"Feedback: {feedback}. Please revise the script based on the feedback."}
        )

    response = client.responses.create(
        model="gpt-4.1",
        input = input,
    )
    return response.output[0].content[0].text