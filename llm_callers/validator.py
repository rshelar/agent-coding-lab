# LLM Caller: Validator.
#
# Validation rules:
# 1. The script is under 120 words.
# 2. The tone is engaging and suitable for TikTok/Reels audience (18–35).
# 3. The output contains clean text (no markdown or formatting artifacts).

from openai import OpenAI
from dotenv import load_dotenv
from schemas.validation_result import ValidationResult

load_dotenv()
client = OpenAI()

MAX_WORD_COUNT = 120

def run_validator(script: str) -> ValidationResult:
    """
    Calls the LLM to validate the script based on the provided validation rules.
    :param script: Script content (text).
    :return: True if the script is good else False.
    """
    if not script:
        raise ValueError("script argument is not provided.")

    word_count = len(script.split())
    if word_count > MAX_WORD_COUNT:
        return ValidationResult(passed=False, feedback=f"Script has {word_count} words. Max allowed: {MAX_WORD_COUNT}")

    response = client.responses.create(
        model="gpt-4.1",
        input=[
            {
                "role": "system",
                "content": (
                    "You are a script validator assistant. "
                    "Validate the given script against the following rules: "
                    "1. The tone is engaging and suitable for TikTok/Reels audience (18–35). "
                    "2. Script contains clean text (no markdown or formatting artifacts). "),
            },
            {
                "role": "user",
                "content": f"Script: {script}",
            },
        ],
        text={
            "format": {
                "type": "json_schema",
                "name": "validation_result",
                "schema": {**ValidationResult.model_json_schema(), "additionalProperties": False},
                "strict": True,
            }
        },
    )
    return ValidationResult.model_validate_json(response.output[0].content[0].text)